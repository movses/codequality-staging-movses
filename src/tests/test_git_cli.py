import io
import os
import tempfile
import zipfile
from unittest.mock import patch

import pytest

import git_cli
from git_cli import shallow_clone_and_zip


_WORKSPACE_TESTS_DIR = os.path.dirname(__file__)


@pytest.fixture
def workspace_tmpdir(monkeypatch):
    """Force shallow_clone_and_zip's tempdir into a workspace-owned location.

    Some local/CI environments (e.g. macOS sandboxes) refuse to create paths
    containing `.git` under `/tmp` or `/private/var/folders/...`. Putting the
    scratch dir under the repo keeps these tests portable.
    """
    real_mkdtemp = tempfile.mkdtemp
    scratch_root = real_mkdtemp(prefix="lambda_sast_tests_", dir=_WORKSPACE_TESTS_DIR)

    def fake_mkdtemp(prefix="tmp", dir=None):
        return real_mkdtemp(prefix=prefix, dir=scratch_root)

    monkeypatch.setattr(git_cli.tempfile, "mkdtemp", fake_mkdtemp)
    try:
        yield scratch_root
    finally:
        import shutil

        shutil.rmtree(scratch_root, ignore_errors=True)


def _fake_run_git_factory(repo_seed_files: dict):
    """Simulate `git fetch`/`checkout` by materializing files in repo_dir.

    Captures every command invoked so the test can assert hook-disable args.
    """
    calls = []

    def fake_run_git(args, timeout=30):
        calls.append(list(args))

        # `git init --quiet <dir>` creates the working dir
        if args[:2] == ["init", "--quiet"]:
            os.makedirs(args[2], exist_ok=True)
            os.makedirs(os.path.join(args[2], ".git"), exist_ok=True)
            return ""

        # `git -C <dir> checkout ...` is where we seed working-tree files
        if len(args) >= 3 and args[0] == "-C" and args[2] == "checkout":
            repo_dir = args[1]
            for path, content in repo_seed_files.items():
                full = os.path.join(repo_dir, path)
                os.makedirs(os.path.dirname(full), exist_ok=True)
                with open(full, "wb") as fh:
                    fh.write(content)
            return ""

        return ""

    return fake_run_git, calls


def test_shallow_clone_and_zip_produces_repo_prefixed_zip(workspace_tmpdir):
    seed = {
        "README.md": b"hello\n",
        "src/app.py": b"print('hi')\n",
    }
    fake_run_git, _calls = _fake_run_git_factory(seed)

    with patch("git_cli._run_git", side_effect=fake_run_git):
        zip_bytes = shallow_clone_and_zip(
            "https://example.com/some/repo.git", "deadbeef"
        )

    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        names = sorted(zf.namelist())

    # All entries live under the `repo/` prefix, matching the layout that
    # clone-proxy previously produced (so `ZipFolder.find_root` still works).
    assert names == ["repo/README.md", "repo/src/app.py"]


def test_shallow_clone_and_zip_strips_dot_git(workspace_tmpdir):
    # Use a non-`hooks` filename so this test is portable to environments
    # (like macOS App Sandbox) that block writing to `.git/hooks`. The
    # production code path strips the entire `.git` tree, so any file under
    # `.git/` exercises the same behavior.
    seed = {
        "README.md": b"hi\n",
        ".git/HEAD": b"ref: refs/heads/main\n",
    }
    fake_run_git, _calls = _fake_run_git_factory(seed)

    with patch("git_cli._run_git", side_effect=fake_run_git):
        zip_bytes = shallow_clone_and_zip("https://example.com/r.git", "abc")

    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        names = zf.namelist()

    assert not any(".git" in name for name in names), names


<<<<<<< Updated upstream
=======
def test_run_git_preserves_carriage_returns():
    """text=True would translate lone \\r in diff output to \\n, corrupting
    the patch structure before parse_diff sees it."""
    with patch("git_cli.subprocess.run") as mock_run:
        mock_run.return_value.returncode = 0
        mock_run.return_value.stdout = b"+foo\rbar\n"
        out = git_cli._run_git(["diff"])

    assert out == "+foo\rbar\n"


def test_zip_working_tree_skips_directories(workspace_tmpdir):
    """Submodule gitlinks are checked out as empty dirs; they must be skipped,
    not opened as files (would raise IsADirectoryError)."""
    repo_dir = tempfile.mkdtemp(prefix="ziptest_", dir=workspace_tmpdir)
    os.makedirs(os.path.join(repo_dir, "vendor/alarm-condition-module"))
    with open(os.path.join(repo_dir, "app.py"), "wb") as fh:
        fh.write(b"print('hi')\n")

    zip_bytes = git_cli._zip_working_tree(
        repo_dir, ["vendor/alarm-condition-module", "app.py", "missing.py"]
    )

    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        assert zf.namelist() == ["app.py"]


>>>>>>> Stashed changes
def test_shallow_clone_and_zip_requires_args():
    with pytest.raises(ValueError):
        shallow_clone_and_zip("", "deadbeef")
    with pytest.raises(ValueError):
        shallow_clone_and_zip("https://example.com/r.git", "")


def test_run_git_always_disables_hooks(workspace_tmpdir):
    """Every git invocation must carry `-c core.hooksPath=/dev/null`."""
    seed = {"file.txt": b"x"}
    fake_run_git, _calls = _fake_run_git_factory(seed)

    captured = []

    def wrapper(args, timeout=30):
        # Replay the assembly that the real _run_git would do, so we observe
        # the exact argv that subprocess.run would have received.
        captured.append(["git"] + git_cli._HOOK_DISABLE_ARGS + list(args))
        return fake_run_git(args, timeout)

    with patch("git_cli._run_git", side_effect=wrapper):
        shallow_clone_and_zip("https://example.com/r.git", "abc")

    assert captured, "expected git_cli to issue git commands"
    for argv in captured:
        assert argv[1:3] == ["-c", "core.hooksPath=/dev/null"], argv

    # Belt and braces: also exercise the real _run_git wrapper directly to
    # confirm the constant is wired into the actual subprocess call.
    with patch("git_cli.subprocess.run") as mock_run:
        mock_run.return_value.returncode = 0
        mock_run.return_value.stdout = b""
        git_cli._run_git(["status"])

    invoked_argv = mock_run.call_args.args[0]
    assert invoked_argv[:3] == ["git", "-c", "core.hooksPath=/dev/null"]
    assert invoked_argv[3:] == ["status"]
