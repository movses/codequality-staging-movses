import io
import os
import subprocess
import tempfile
import shutil
import zipfile
from logger import logger as LOG


def sparse_clone_and_extract(params: dict, start_sha: str, end_sha: str,
                              start_files: list, end_files: list,
                              prev_scan_sha: str = None, diff_files: list = None) -> dict:
    """Single blobless clone with sparse checkout.

    Downloads only the blobs for specified files (not the entire repo snapshot).
    All SHAs are available from the blobless clone without tip-SHA restrictions.

    Returns dict:
      - start_zip: bytes (zip of start files)
      - end_zip: bytes (zip of end files)
      - diff_output: str or None (unified diff if prev_scan_sha given)
    """
    git_url = construct_azure_git_url(params)
    if not git_url:
        raise RuntimeError("Cannot construct Azure DevOps git URL")

    repo_dir = tempfile.mkdtemp(prefix="git_sparse_", dir="/tmp")
    try:
        # Union of all files for sparse checkout
        all_files = list(set(start_files + end_files + (diff_files or [])))

        # 1. Blobless clone (all commits/trees, zero blobs)
        LOG.info("sparse_clone_and_extract: cloning with --filter=blob:none")
        run_git(["clone", "--filter=blob:none", "--no-checkout", git_url, repo_dir], timeout=120)

        # 2. Sparse checkout for specific files only
        run_git(["-C", repo_dir, "sparse-checkout", "init", "--no-cone"], timeout=10)
        run_git(["-C", repo_dir, "sparse-checkout", "set", "--no-cone"] + all_files, timeout=10)

        # 3. Checkout start_sha, zip those files (lazily fetches only these blobs)
        LOG.info("sparse_clone_and_extract: checking out start_sha %s", start_sha[:12])
        run_git(["-C", repo_dir, "checkout", start_sha], timeout=60)
        start_zip = _zip_working_tree(repo_dir, start_files)

        # 4. Checkout end_sha, zip those files (lazily fetches only these blobs)
        LOG.info("sparse_clone_and_extract: checking out end_sha %s", end_sha[:12])
        run_git(["-C", repo_dir, "checkout", end_sha], timeout=60)
        end_zip = _zip_working_tree(repo_dir, end_files)

        # 5. Diff (prev_scan_sha blobs lazily fetched on demand)
        diff_output = None
        if prev_scan_sha and diff_files:
            LOG.info("sparse_clone_and_extract: computing diff %s..%s", prev_scan_sha[:12], end_sha[:12])
            diff_output = get_diff_output(repo_dir, prev_scan_sha, end_sha, diff_files)

        LOG.info("sparse_clone_and_extract: done (start=%d files, end=%d files)",
                 _count_zip_entries(start_zip), _count_zip_entries(end_zip))

        return {
            "start_zip": start_zip,
            "end_zip": end_zip,
            "diff_output": diff_output,
        }
    except Exception as e:
        LOG.warning("sparse_clone_and_extract failed: %s", e)
        raise
    finally:
        shutil.rmtree(repo_dir, ignore_errors=True)


def _zip_working_tree(repo_dir: str, file_list: list) -> bytes:
    """Create zip bytes from files present in the working tree.

    Files that don't exist at this commit are silently skipped.
    """
    buf = io.BytesIO()
    found = 0
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zipf:
        for f in file_list:
            filepath = os.path.join(repo_dir, f)
            if os.path.exists(filepath):
                with open(filepath, "rb") as fh:
                    zipf.writestr(f, fh.read())
                found += 1

    skipped = len(file_list) - found
    if skipped > 0:
        LOG.info("_zip_working_tree: skipped %d non-existent file(s)", skipped)

    buf.seek(0)
    return buf.read()


def _count_zip_entries(zip_bytes: bytes) -> int:
    """Count entries in a zip for logging."""
    with zipfile.ZipFile(io.BytesIO(zip_bytes), "r") as zf:
        return len(zf.filelist)


def get_diff_output(repo_dir: str, previous_scan_commit_sha: str, end_sha: str,
                    file_list: list = None) -> str:
    """Run git diff between two commits, optionally scoped to specific files."""
    cmd = ["-C", repo_dir, "diff", previous_scan_commit_sha, end_sha]
    if file_list:
        cmd.append("--")
        cmd.extend(file_list)
    return run_git(cmd, timeout=30)


def construct_azure_git_url(params: dict) -> str | None:
    """Build authenticated Azure DevOps cloud git URL."""
    scm_repo_url = params.get("scm_repo_url", "")
    if scm_repo_url:
        return scm_repo_url

    LOG.warning("repo url is not found")
    return None


def _git_env() -> dict:
    """Build env for git subprocess: inherit system env, disable terminal prompts."""
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    return env


def run_git(args: list, timeout: int = 30) -> str:
    """Run a git command and return stdout as text."""
    cmd = ["git"] + args
    result = subprocess.run(
        cmd, capture_output=True, text=True, timeout=timeout,
        env=_git_env()
    )
    if result.returncode != 0:
        raise RuntimeError(f"git {' '.join(args[:2])} failed: {result.stderr[:200]}")
    return result.stdout


def run_git_bytes(args: list, timeout: int = 30) -> bytes:
    """Run a git command and return stdout as raw bytes."""
    cmd = ["git"] + args
    result = subprocess.run(
        cmd, capture_output=True, text=False, timeout=timeout,
        env=_git_env()
    )
    if result.returncode != 0:
        raise RuntimeError(f"git {' '.join(args[:2])} failed: {result.stderr[:200]}")
    return result.stdout
