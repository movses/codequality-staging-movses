import io
import os
import subprocess
import tempfile
import shutil
import zipfile
from logger import logger as LOG


def sparse_clone_and_extract(params: dict, start_sha: str, end_sha: str,
                             prev_scan_sha: str, start_files: list, end_files: list) -> dict:

    """blobless clone with sparse checkout.

        Returns:
      - start_zip: zip of start files
      - end_zip: zip of end files
      - diff_output: diff between current and previous scan
    """
    git_url = params.get("scm_repo_url")

    repo_dir = tempfile.mkdtemp(prefix="git_sparse_", dir="/tmp")
    try:
        # 0. Union of all files for sparse checkout
        all_changed_files = list(set(start_files + end_files))

        # 1. Blobless clone (all commits/trees, zero blobs)
        LOG.info("sparse_clone_and_extract: cloning with --filter=blob:none")
        _run_git(["clone", "--filter=blob:none", "--no-checkout", git_url, repo_dir], timeout=60)

        # 2. Sparse checkout for specific files only
        _run_git(["-C", repo_dir, "sparse-checkout", "init", "--no-cone"], timeout=10)
        _run_git(["-C", repo_dir, "sparse-checkout", "set", "--no-cone"] + all_changed_files, timeout=10)

        # 3. Checkout start_sha, zip those files (lazily fetches only these blobs)
        LOG.info("sparse_clone_and_extract: checking out start_sha")
        _run_git(["-C", repo_dir, "checkout", start_sha], timeout=60)
        start_zip = _zip_working_tree(repo_dir, start_files)

        # 4. Checkout end_sha, zip those files (lazily fetches only these blobs)
        LOG.info("sparse_clone_and_extract: checking out end_sha")
        _run_git(["-C", repo_dir, "checkout", end_sha], timeout=60)
        end_zip = _zip_working_tree(repo_dir, end_files)

        # 5. Diff against previous scan commit, scoped to changed files (no extra fetch needed since all trees are present)
        LOG.info("sparse_clone_and_extract: computing diff")
        diff_output = get_diff_output(repo_dir, prev_scan_sha, end_sha, end_files)

        return {
            "start_zip": start_zip,
            "end_zip": end_zip,
            "diff_output": diff_output,
        }
    except Exception as e:
        LOG.warning("sparse_clone_and_extract failed: %s", e)
    finally:
        shutil.rmtree(repo_dir, ignore_errors=True)


def _zip_working_tree(repo_dir: str, file_list: list) -> bytes:
    """Create zip bytes from files present in the working tree. """
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zipf:
        for f in file_list:
            filepath = os.path.join(repo_dir, f)
            if os.path.exists(filepath):
                with open(filepath, "rb") as fh:
                    zipf.writestr(f, fh.read())

    buf.seek(0)
    return buf.read()


def get_diff_output(repo_dir: str, previous_scan_commit_sha: str, end_sha: str,
                    file_list: list = None) -> str:
    """Run git diff between two commits, optionally scoped to specific files."""
    cmd = ["-C", repo_dir, "diff", previous_scan_commit_sha, end_sha]
    if file_list:
        cmd.append("--")
        cmd.extend(file_list)
    return _run_git(cmd, timeout=30)


def _run_git(args: list, timeout: int = 30) -> str:
    """Run a git command and return stdout as text."""
    cmd = ["git"] + args
    result = subprocess.run(
        cmd, capture_output=True, text=True, timeout=timeout,
        env={"GIT_TERMINAL_PROMPT": "0", "PATH": "/usr/bin:/usr/local/bin"}
    )
    if result.returncode != 0:
        raise RuntimeError(f"git {' '.join(args[:2])} failed: {result.stderr[:200]}")
    return result.stdout
