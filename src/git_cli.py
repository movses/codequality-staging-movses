import io
import os
import subprocess
import tempfile
import time
import shutil
import zipfile
from config import IS_ISOLATED_LAMBDA
from patch_parser import parse_diff
from logger import logger as LOG

# Customer repos may contain malicious git hooks under .git/hooks. We point
# core.hooksPath at /dev/null so checkout/merge/etc. never execute them.
_HOOK_DISABLE_ARGS = ["-c", "core.hooksPath=/dev/null"]

# Full shallow clones of customer repos can be much larger than the partial
# sparse fetches, so they get their own (longer) timeout budget.
SHALLOW_CLONE_TIMEOUT = 600  # 10 minutes


def sparse_clone_and_extract(git_url: str, start_sha: str, end_sha: str,
                             prev_scan_sha: str, start_files: list, end_files: list) -> dict:
    """blobless clone with sparse checkout.

        Returns:
      - start_zip: zip of start files
      - end_zip: zip of end files
      - added_lines: array of added line numbers per file
    """
    if IS_ISOLATED_LAMBDA != "1":
        raise RuntimeError(
            "sparse_clone_and_extract requires IS_ISOLATED_LAMBDA=1 (refusing to run in shared lambda)"
        )

    if not git_url:
        raise ValueError("git_url is required for sparse clone")

    repo_dir = tempfile.mkdtemp(prefix="git_sparse_", dir="/tmp")
    try:
        # 0. Union of all files for sparse checkout
        all_changed_files = list(set(start_files + end_files))

        # 1. Blobless fetch of only the commits we compare (zero blobs)
        fetch_shas = [sha for sha in dict.fromkeys([start_sha, end_sha, prev_scan_sha]) if sha]
        LOG.info("sparse_clone_and_extract: blobless fetch of %d commit(s)", len(fetch_shas))
        _fetch_commits_blobless(repo_dir, git_url, fetch_shas, timeout=80)

        # 2. Sparse checkout for specific files only
        LOG.info("sparse checkout setup for filepaths")
        _run_git(["-C", repo_dir, "sparse-checkout", "init", "--no-cone"])
        _run_git(["-C", repo_dir, "sparse-checkout", "set", "--no-cone", "--"] + all_changed_files)

        # 3. Checkout start_sha, zip those files (lazily fetches only these blobs)
        LOG.info("sparse_clone_and_extract: checking out start_sha")
        _run_git(["-C", repo_dir, "checkout", start_sha], timeout=60)
        start_zip = _zip_working_tree(repo_dir, start_files)

        # 4. Checkout end_sha, zip those files (lazily fetches only these blobs)
        LOG.info("sparse_clone_and_extract: checking out end_sha")
        _run_git(["-C", repo_dir, "checkout", end_sha], timeout=60)
        end_zip = _zip_working_tree(repo_dir, end_files)

        # 5. Diff via git CLI (handles lazy blob fetch) + pygit2 parsing
        LOG.info("sparse_clone_and_extract: computing diff")
        added_lines = _get_changed_lines(repo_dir, prev_scan_sha, end_sha, end_files)

        return {
            "start_zip": start_zip,
            "end_zip": end_zip,
            "added_lines": added_lines,
        }
    except Exception as e:
        LOG.error("sparse_clone_and_extract failed: %s", e)
        raise
    finally:
        shutil.rmtree(repo_dir, ignore_errors=True)


def _fetch_commits_blobless(repo_dir: str, git_url: str, shas: list, timeout: int) -> None:
    """Create a blobless partial repo holding only `shas`.

    `git clone --filter=blob:none` still transfers every commit and tree of every
    ref, which is what blows the timeout on large repos. We only ever compare a
    handful of commits, so fetch exactly those at depth 1. Passing --filter on the
    first fetch registers origin as a promisor remote, which is what lets the
    sparse checkouts fetch blobs on demand.

    Requires the remote to allow fetching by sha, same as shallow_clone_and_zip.
    """
    if not shas:
        # An empty refspec list would make git fall back to its default refspec,
        # i.e. the full fetch this function exists to avoid.
        raise ValueError("blobless fetch requires at least one commit sha")

    _run_git(["init", "--quiet", repo_dir])
    _run_git(["-C", repo_dir, "remote", "add", "origin", git_url])
    try:
        # Expected to work most of the time, but if it doesn't, we need to retry
        _run_git(
            ["-C", repo_dir, "fetch", "--filter=blob:none", "--depth=1", "--no-tags",
             "origin", *shas],
            timeout=timeout,
        )
    except Exception:
        # A killed fetch leaves lock files in .git that would fail the retry, so start clean
        shutil.rmtree(os.path.join(repo_dir, ".git"), ignore_errors=True)
        _run_git(["init", "--quiet", repo_dir])
        _run_git(["-C", repo_dir, "remote", "add", "origin", git_url])
        _run_git(
            ["-C", repo_dir, "fetch", "--filter=blob:none", "--depth=1", "--no-tags",
             "origin", *shas],
            timeout=timeout,
        )
    # `git clone --no-checkout` left HEAD resolvable, `git init` leaves it unborn.
    # Detach it onto a fetched commit so the sparse-checkout steps below start from
    # the same state they always did.
    _run_git(["-C", repo_dir, "update-ref", "--no-deref", "HEAD", shas[0]])


def _zip_working_tree(repo_dir: str, file_list: list) -> bytes:
    """Create zip bytes from files present in the working tree. """
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zipf:
        for f in file_list:
            filepath = os.path.join(repo_dir, f)
            # Changed paths can be non-files: submodule pointers (checked out
            # as empty dirs) or symlinks resolving to dirs. Skip those.
            if os.path.isfile(filepath):
                with open(filepath, "rb") as fh:
                    zipf.writestr(f, fh.read())
            elif os.path.exists(filepath):
                LOG.info("_zip_working_tree: skipping non-file path %s", f)

    buf.seek(0)
    return buf.read()


def _get_changed_lines(repo_dir: str, old_sha: str, new_sha: str,
                       file_list: list = None) -> dict:
    """Run git diff and parse into added_lines per file.

    Empty (0-byte) regular files are stripped from the pathspec: they produce
    header-only diff sections (no ---/+++/hunks) that trip libgit2's patch
    parser, and they have no lines that could ever produce a scanner finding
    anyway, so their absence from the result is behaviorally moot. Assumes
    the working tree is at new_sha, which sparse_clone_and_extract guarantees
    by calling `git checkout end_sha` before this function.
    """
    if file_list:
        non_empty_files = []
        for path in file_list:
            if _is_empty_working_tree_file(repo_dir, path):
                continue
            non_empty_files.append(path)
        file_list = non_empty_files
        if not file_list:
            return {}

    cmd = ["-C", repo_dir, "diff", "-M", old_sha, new_sha]
    if file_list:
        cmd.append("--")
        cmd.extend(file_list)
    diff_text = _run_git(cmd)
    return parse_diff(diff_text)


def _is_empty_working_tree_file(repo_dir: str, path: str) -> bool:
    full = os.path.join(repo_dir, path)
    if os.path.islink(full):
        # symlinks diff as blob content (their target string), never header-only
        return False
    return os.path.isfile(full) and os.path.getsize(full) == 0


def shallow_clone_and_zip(git_url: str, commit_sha: str, scm_type: str) -> bytes:
    """Shallow-clone a repo at a specific commit and return a zip of its working tree.

    We fetch only the requested commit (depth 1), strip the .git directory, and zip
    the contents under a `repo/` prefix so the resulting layout matches what clone-proxy
    used to return (and what `ZipFolder.find_root` expects: archives have one root folder,
    whatever its name). Azure DevOps archives have none and find_root never strips one for
    Azure, so for Azure the files are zipped without it.
    """
    if not git_url:
        raise ValueError("git_url is required for shallow clone")
    if not commit_sha:
        raise ValueError("commit_sha is required for shallow clone")

    repo_dir = tempfile.mkdtemp(prefix="git_shallow_", dir="/tmp")

    if IS_ISOLATED_LAMBDA != "1":
        raise RuntimeError(
            "shallow_clone_and_zip requires IS_ISOLATED_LAMBDA=1 (refusing to run in shared lambda)"
        )

    try:
        # Fetch the specific commit only. Works for any commit reachable on
        # the remote when the server allows uploadpack.allowReachableSHA1InWant
        # (default on GitHub, GitLab, Bitbucket, Azure DevOps).
        LOG.info("shallow_clone_and_zip: init + fetch depth=1")
        _run_git(["init", "--quiet", repo_dir])
        _run_git(["-C", repo_dir, "remote", "add", "origin", git_url])
        _run_git(
            ["-C", repo_dir, "fetch", "--depth=1", "origin", commit_sha],
            timeout=SHALLOW_CLONE_TIMEOUT,
        )
        _run_git(
            ["-C", repo_dir, "checkout", "--quiet", "FETCH_HEAD"],
            timeout=SHALLOW_CLONE_TIMEOUT,
        )

        # Strip .git so neither hook scripts nor metadata reach scanners.
        shutil.rmtree(os.path.join(repo_dir, ".git"), ignore_errors=True)

        # find_root expects one root folder (any name), except for Azure DevOps archives
        arcname_prefix = "" if scm_type == "azure_devops" else "repo"
        return _zip_directory(repo_dir, arcname_prefix=arcname_prefix)
    except Exception as e:
        LOG.error("shallow_clone_and_zip failed: %s", e)
        raise
    finally:
        shutil.rmtree(repo_dir, ignore_errors=True)


def _zip_directory(root_dir: str, arcname_prefix: str = "") -> bytes:
    """Zip every file under `root_dir`, optionally placing them under a prefix."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zipf:
        for dirpath, _dirnames, filenames in os.walk(root_dir):
            for filename in filenames:
                filepath = os.path.join(dirpath, filename)
                rel = os.path.relpath(filepath, root_dir)
                arcname = os.path.join(arcname_prefix, rel) if arcname_prefix else rel
                try:
                    zipf.write(filepath, arcname=arcname)
                except FileNotFoundError:
                    # os.walk lists dangling symlinks; write follows them and raises, skip file and log it
                    LOG.info("_zip_directory: skipping missing path %s", rel)
    buf.seek(0)
    return buf.read()


def _run_git(args: list, timeout: int = 30) -> str:
    """Run a git command and return stdout as text.

    All invocations run with `core.hooksPath=/dev/null` to prevent execution
    of any hook scripts that may live in customer repos.
    """
    cmd = ["git"] + _HOOK_DISABLE_ARGS + args

    # Fail fast on auth errors instead of hanging for interactive password input
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"

    start = time.monotonic()
    try:
        # Capture bytes, not text: text=True enables universal newlines, which
        # rewrites lone \r inside diff content lines to \n and corrupts the
        # patch structure that parse_diff relies on.
        result = subprocess.run(
            cmd, capture_output=True, timeout=timeout,
            env=env
        )
    except Exception:
        # If the above subprocess call gets logged, it would also log the cmd including the token.
        # This fallback avoids logging repo tokens
        duration_ms = int((time.monotonic() - start) * 1000)
        LOG.error(f"git {' '.join(args[:1])} failed", extra={"duration_ms": duration_ms, "arg2": args[1]})

        raise RuntimeError(f"git {' '.join(args[:2])} failed")
    if result.returncode != 0:
        stderr = result.stderr.decode("utf-8", errors="replace")
        raise RuntimeError(f"git {' '.join(args[:2])} failed: {stderr}")
    return result.stdout.decode("utf-8", errors="replace")
