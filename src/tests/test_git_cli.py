import io
import os
import subprocess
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
            "https://example.com/some/repo.git", "deadbeef", "github"
        )

    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        names = sorted(zf.namelist())

    # All entries live under the `repo/` prefix, matching the layout that
    # clone-proxy previously produced (so `ZipFolder.find_root` still works).
    assert names == ["repo/README.md", "repo/src/app.py"]


def test_shallow_clone_and_zip_for_azure_devops_has_no_root_folder(workspace_tmpdir):
    fake_run_git, _calls = _fake_run_git_factory({"README.md": b"hello\n", "src/app.py": b"print('hi')\n"})

    with patch("git_cli._run_git", side_effect=fake_run_git):
        zip_bytes = shallow_clone_and_zip("https://example.com/some/repo.git", "deadbeef", "azure_devops")

    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        assert sorted(zf.namelist()) == ["README.md", "src/app.py"]


@pytest.mark.parametrize("scm_type", ["azure_devops", "github", "gitlab", "bitbucket"])
def test_get_scm_repo_full_scan_paths_have_no_root_folder(monkeypatch, workspace_tmpdir, scm_type):
    """End to end with real git: the paths the scanners see must not start with `repo/`."""
    import scm

    monkeypatch.setattr(git_cli, "IS_ISOLATED_LAMBDA", "1")
    bare_dir, shas = _init_bare_remote_with_commits(
        workspace_tmpdir, {"override-investigation/index.js": b"var a = 1;\n"},
    )

    folder = scm.get_scm_repo(scm_type, {
        "git_url": bare_dir, "commit_sha": shas[0],
        "scm_repo_download_url": "https://example.com/zip", "scm_repo_uid": "uid",
    })

    assert [str(path) for path in folder.file_pathes()] == ["override-investigation/index.js"]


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
        zip_bytes = shallow_clone_and_zip("https://example.com/r.git", "abc", "github")

    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        names = zf.namelist()

    assert not any(".git" in name for name in names), names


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


def test_zip_directory_skips_dangling_symlink(workspace_tmpdir):
    """ZipFile.write follows dangling symlinks and raises FileNotFoundError."""
    repo_dir = tempfile.mkdtemp(prefix="ziptest_", dir=workspace_tmpdir)
    os.makedirs(os.path.join(repo_dir, "src"))
    with open(os.path.join(repo_dir, "src/ok.json"), "wb") as fh:
        fh.write(b"{}\n")
    os.symlink("does-not-exist.json", os.path.join(repo_dir, "src/missing.json"))
    os.symlink("ok.json", os.path.join(repo_dir, "src/link_ok.json"))

    zip_bytes = git_cli._zip_directory(repo_dir, arcname_prefix="repo")

    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        assert sorted(zf.namelist()) == ["repo/src/link_ok.json", "repo/src/ok.json"]


def test_shallow_clone_and_zip_requires_args():
    with pytest.raises(ValueError):
        shallow_clone_and_zip("", "deadbeef", "github")
    with pytest.raises(ValueError):
        shallow_clone_and_zip("https://example.com/r.git", "", "github")


def _init_repo_with_two_commits(root, files_before, files_after):
    """Create a real git repo with two commits, return (repo_dir, sha1, sha2).

    Uses real git so the tests exercise actual git output — the whole point
    of the two-step diff strategy is compatibility with real git constructs
    (empty files, renames, mode changes) that mocked output can't reproduce.
    """
    repo_dir = tempfile.mkdtemp(prefix="repo_", dir=root)

    def run(*args):
        subprocess.run(["git", "-C", repo_dir] + list(args), check=True,
                       capture_output=True)

    # --template= skips copying sample hooks; some local sandboxes block
    # writes under .git/hooks even when the repo itself is writable.
    subprocess.run(
        ["git", "init", "-q", "--template=", repo_dir],
        check=True, capture_output=True,
    )
    run("config", "user.email", "t@t.t")
    run("config", "user.name", "t")

    def write_tree(files):
        for path, content in files.items():
            full = os.path.join(repo_dir, path)
            os.makedirs(os.path.dirname(full), exist_ok=True) if os.path.dirname(path) else None
            with open(full, "wb") as fh:
                fh.write(content)

    def rev_parse_head():
        return subprocess.run(
            ["git", "-C", repo_dir, "rev-parse", "HEAD"],
            check=True, capture_output=True, text=True,
        ).stdout.strip()

    write_tree(files_before)
    run("add", "-A")
    run("commit", "-qm", "before")
    sha1 = rev_parse_head()

    # wipe working tree of files that were before but not after (i.e. deletions)
    for path in files_before:
        if path not in files_after:
            os.remove(os.path.join(repo_dir, path))

    write_tree(files_after)
    run("add", "-A")
    run("commit", "-qm", "after")
    sha2 = rev_parse_head()

    return repo_dir, sha1, sha2


def _init_repo_with_commits(root, *file_snapshots):
    """Create a real git repo with one commit per file snapshot.

    Returns (repo_dir, [sha1, sha2, ...]) in commit order. Used by the sparse
    clone tests that need three distinct shas (start / end / prev_scan).
    """
    if len(file_snapshots) < 1:
        raise ValueError("need at least one file snapshot")

    repo_dir = tempfile.mkdtemp(prefix="repo_", dir=root)

    def run(*args):
        subprocess.run(
            ["git", "-C", repo_dir] + list(args),
            check=True, capture_output=True,
        )

    subprocess.run(
        ["git", "init", "-q", "--template=", repo_dir],
        check=True, capture_output=True,
    )
    run("config", "user.email", "t@t.t")
    run("config", "user.name", "t")

    def write_tree(files):
        for path, content in files.items():
            full = os.path.join(repo_dir, path)
            if os.path.dirname(path):
                os.makedirs(os.path.dirname(full), exist_ok=True)
            with open(full, "wb") as fh:
                fh.write(content)

    def rev_parse_head():
        return subprocess.run(
            ["git", "-C", repo_dir, "rev-parse", "HEAD"],
            check=True, capture_output=True, text=True,
        ).stdout.strip()

    shas = []
    previous_paths = set()
    for i, files in enumerate(file_snapshots):
        for path in previous_paths - set(files):
            os.remove(os.path.join(repo_dir, path))
        write_tree(files)
        run("add", "-A")
        run("commit", "-qm", f"commit-{i}")
        shas.append(rev_parse_head())
        previous_paths = set(files)

    return repo_dir, shas


def test_get_changed_lines_with_empty_added_file(workspace_tmpdir):
    """Regression: empty added file (.gitkeep) alongside a modified file.

    Prior behavior: full `git diff` was fed to pygit2, which raised
    `GitError: invalid patch header at line N` because the empty file's
    section has no ---/+++/hunk lines. The whole diff parse would fail,
    causing sparse_clone_and_extract to bail and fall back to API download.

    Now: empty files are filtered from the pathspec before `git diff` runs.
    They're absent from the result — which is fine, they have no lines that
    could produce a scanner finding.
    """
    repo_dir, sha1, sha2 = _init_repo_with_two_commits(
        workspace_tmpdir,
        files_before={"existing.txt": b"hello\n"},
        files_after={"existing.txt": b"hello\ncontent\n", "brand_new_empty.gitkeep": b""},
    )

    result = git_cli._get_changed_lines(
        repo_dir, sha1, sha2,
        file_list=["existing.txt", "brand_new_empty.gitkeep"],
    )

    assert "brand_new_empty.gitkeep" not in result
    assert result["existing.txt"]["all_lines"] is False
    assert result["existing.txt"]["added_lines"] == [2]


def test_get_changed_lines_with_only_empty_added_file(workspace_tmpdir):
    """Only an empty added file in the diff — must not raise."""
    repo_dir, sha1, sha2 = _init_repo_with_two_commits(
        workspace_tmpdir,
        files_before={"existing.txt": b"hello\n"},
        files_after={"existing.txt": b"hello\n", "brand_new_empty.gitkeep": b""},
    )

    result = git_cli._get_changed_lines(
        repo_dir, sha1, sha2,
        file_list=["existing.txt", "brand_new_empty.gitkeep"],
    )

    assert result == {}


def test_get_changed_lines_with_empty_deleted_file(workspace_tmpdir):
    """Empty deleted file — must not appear in result, other files parse normally.

    In production, deleted files aren't in `end_files` (nothing to download
    from end_sha), so they never enter the pathspec. This test mirrors that.
    """
    repo_dir, sha1, sha2 = _init_repo_with_two_commits(
        workspace_tmpdir,
        files_before={"existing.txt": b"hello\n", "to_delete.gitkeep": b""},
        files_after={"existing.txt": b"hello\nmore\n"},
    )

    result = git_cli._get_changed_lines(
        repo_dir, sha1, sha2,
        file_list=["existing.txt"],  # matches production: deleted paths absent
    )

    assert "to_delete.gitkeep" not in result
    assert result["existing.txt"]["added_lines"] == [2]


def test_get_changed_lines_empty_at_old_content_at_new(workspace_tmpdir):
    """File was empty at prev_scan, has content at end_sha (M with e69de29 old blob).

    Guards against a subtle over-filtering: the empty-file filter checks the
    working tree (at end_sha), NOT the old blob. A file whose OLD side was
    empty but whose NEW side has content must pass through and have its
    added lines correctly extracted — git produces a well-formed patch here
    (`--- a/f`, `+++ b/f`, `@@ -0,0 +1,N @@`), so pygit2 parses it fine.
    """
    repo_dir, sha1, sha2 = _init_repo_with_two_commits(
        workspace_tmpdir,
        files_before={"stub.py": b"", "other.txt": b"hello\n"},
        files_after={"stub.py": b"import os\nprint(os.getcwd())\n", "other.txt": b"hello\n"},
    )

    result = git_cli._get_changed_lines(
        repo_dir, sha1, sha2, file_list=["stub.py", "other.txt"],
    )

    assert result["stub.py"]["all_lines"] is False
    assert result["stub.py"]["added_lines"] == [1, 2]


def test_get_changed_lines_when_every_requested_file_is_empty(workspace_tmpdir):
    """Guard: when the empty-file filter empties `file_list` entirely, we must
    NOT fall through into an unfiltered `git diff` of the whole commit pair.

    Without the early return, the `if file_list` gate would silently drop the
    `--` pathspec, causing git to diff every changed file in the two commits.
    That both violates the sparse-clone scope (fetching blobs for unrequested
    files) AND can re-trigger the exact header-only parser failure this filter
    was added to prevent (if any of those unrequested files is an empty add).

    Reachable in production: `.aikido` is auto-appended to `end_files` and can
    legitimately be empty; if the only other requested files are `.gitkeep`
    stubs, every requested path is 0-byte.
    """
    repo_dir, sha1, sha2 = _init_repo_with_two_commits(
        workspace_tmpdir,
        files_before={"unrelated.py": b"hello\n", ".aikido": b""},
        files_after={
            "unrelated.py": b"goodbye\n",          # changed but NOT requested
            ".aikido": b"",                        # requested, empty at end_sha
            "new_stub.gitkeep": b"",               # requested, empty at end_sha
        },
    )

    result = git_cli._get_changed_lines(
        repo_dir, sha1, sha2,
        file_list=[".aikido", "new_stub.gitkeep"],  # both empty at end_sha
    )

    # Must return empty — caller didn't ask about unrelated.py, and both
    # requested files are empty (no lines that could produce findings).
    assert result == {}


def test_get_changed_lines_handles_empty_dot_aikido_gracefully(workspace_tmpdir):
    """`.aikido` is auto-appended to end_files by the caller. In the common case
    where it's an empty placeholder (or absent from a customer repo), the diff
    pipeline must not blow up. The filter drops it and the modified code file
    still parses normally.

    Note: an ultra-rare edge case remains — if `.aikido` was empty at prev_scan
    AND got deleted before end_sha, git emits a header-only deletion section
    that libgit2 still can't parse. That case falls back to API download
    (same behavior as before this fix), not silent corruption.
    """
    repo_dir, sha1, sha2 = _init_repo_with_two_commits(
        workspace_tmpdir,
        files_before={"app.py": b"hello\n", ".aikido": b""},
        files_after={"app.py": b"changed\n", ".aikido": b""},
    )

    result = git_cli._get_changed_lines(
        repo_dir, sha1, sha2,
        file_list=["app.py", ".aikido"],  # matches production: .aikido always appended
    )

    assert ".aikido" not in result
    assert result["app.py"]["added_lines"] == [1]


def test_get_changed_lines_does_not_filter_symlink_to_empty_target(workspace_tmpdir):
    """Symlinks are stored as blob content (the target string), not header-only.
    A symlink whose target file is empty must NOT be filtered — its diff is fine."""
    repo_dir, sha1, sha2 = _init_repo_with_two_commits(
        workspace_tmpdir,
        files_before={"existing.txt": b"hello\n"},
        files_after={"existing.txt": b"hello\nmore\n"},
    )
    # Add a symlink whose target is an empty file — the symlink itself is a
    # non-empty blob (contains the target path), but os.path.getsize follows
    # the link. The islink guard must prevent filtering.
    empty_target = os.path.join(repo_dir, "empty_target")
    open(empty_target, "wb").close()
    os.symlink("empty_target", os.path.join(repo_dir, "link.txt"))

    assert git_cli._is_empty_working_tree_file(repo_dir, "link.txt") is False
    assert git_cli._is_empty_working_tree_file(repo_dir, "empty_target") is True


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
        shallow_clone_and_zip("https://example.com/r.git", "abc", "github")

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


def test_fetch_commits_blobless_never_does_a_full_clone():
    """A full `git clone --filter=blob:none` still transfers every commit and
    tree of every ref, which is what timed out on large repos."""
    calls = []

    def fake_run_git(args, timeout=30):
        calls.append(list(args))
        return ""

    with patch("git_cli._run_git", side_effect=fake_run_git):
        git_cli._fetch_commits_blobless(
            "/tmp/repo", "https://example.com/r.git", ["sha_start", "sha_end"], timeout=60
        )

    assert not any("clone" in args for args in calls), calls

    fetch = next(args for args in calls if "fetch" in args)
    assert "--filter=blob:none" in fetch
    assert "--depth=1" in fetch
    # Only the commits we compare, never the remote's default refspec.
    assert fetch[fetch.index("origin") + 1:] == ["sha_start", "sha_end"]


def test_fetch_commits_blobless_rejects_empty_shas():
    """`git fetch origin` with no refspec falls back to fetching everything,
    which would silently reintroduce the full transfer."""
    with patch("git_cli._run_git") as run_git:
        with pytest.raises(ValueError):
            git_cli._fetch_commits_blobless(
                "/tmp/repo", "https://example.com/r.git", [], timeout=60
            )

    run_git.assert_not_called()


def test_fetch_commits_blobless_command_sequence_and_timeout():
    """init → remote add → filtered depth-1 fetch → detach HEAD onto first sha.

    `git init` leaves HEAD unborn; without update-ref the later sparse-checkout
    steps would not start from the same resolvable-HEAD state as the old
    `clone --no-checkout` path.
    """
    calls = []

    def fake_run_git(args, timeout=30):
        calls.append((list(args), timeout))
        return ""

    with patch("git_cli._run_git", side_effect=fake_run_git):
        git_cli._fetch_commits_blobless(
            "/tmp/repo",
            "https://tok@example.com/r.git",
            ["sha_a", "sha_b"],
            timeout=60,
        )

    assert [args for args, _ in calls] == [
        ["init", "--quiet", "/tmp/repo"],
        ["-C", "/tmp/repo", "remote", "add", "origin", "https://tok@example.com/r.git"],
        ["-C", "/tmp/repo", "fetch", "--filter=blob:none", "--depth=1", "--no-tags",
         "origin", "sha_a", "sha_b"],
        ["-C", "/tmp/repo", "update-ref", "--no-deref", "HEAD", "sha_a"],
    ]
    # Only the network-bound fetch uses the caller's timeout budget.
    fetch_timeout = next(timeout for args, timeout in calls if "fetch" in args)
    assert fetch_timeout == 60


def test_fetch_commits_blobless_retries_once_in_a_clean_repo():
    calls = []

    def fake_run_git(args, timeout=30):
        calls.append(list(args))
        if "fetch" in args and sum("fetch" in a for a in calls) == 1:
            raise RuntimeError("git -C failed")
        return ""

    with patch("git_cli._run_git", side_effect=fake_run_git):
        git_cli._fetch_commits_blobless("/tmp/repo", "https://example.com/r.git", ["sha_a"], timeout=60)

    assert [a[0] if a[0] != "-C" else a[2] for a in calls] == [
        "init", "remote", "fetch", "init", "remote", "fetch", "update-ref",
    ]


def test_fetch_commits_blobless_recovers_after_a_killed_first_attempt(workspace_tmpdir):
    """A fetch killed by its timeout leaves .git/shallow.lock behind, which makes git
    refuse further fetches in that repo. The retry must start from a clean repo."""
    bare_dir, shas = _init_bare_remote_with_commits(
        workspace_tmpdir, {"app.py": b"v1\n"}, {"app.py": b"v1\nv2\n"},
    )
    dest = tempfile.mkdtemp(prefix="dest_", dir=workspace_tmpdir)
    real_run_git = git_cli._run_git
    fetch_count = [0]

    def first_fetch_gets_killed(args, timeout=30):
        if "fetch" in args:
            fetch_count[0] += 1
            if fetch_count[0] == 1:
                open(os.path.join(dest, ".git", "shallow.lock"), "w").close()
                raise RuntimeError("git -C failed")
        return real_run_git(args, timeout)

    with patch("git_cli._run_git", side_effect=first_fetch_gets_killed):
        git_cli._fetch_commits_blobless(dest, bare_dir, shas, timeout=30)

    for sha in shas:
        obj_type = subprocess.run(
            ["git", "-C", dest, "cat-file", "-t", sha], check=True, capture_output=True, text=True,
        ).stdout.strip()
        assert obj_type == "commit"


def test_sparse_clone_and_extract_passes_deduped_nonempty_shas(monkeypatch, workspace_tmpdir):
    """Caller builds the sha list once; duplicates (start==prev) and empty values
    must not inflate the fetch refspec."""
    monkeypatch.setattr(git_cli, "IS_ISOLATED_LAMBDA", "1")
    captured = {}

    def fake_fetch(repo_dir, git_url, shas, timeout):
        captured["git_url"] = git_url
        captured["shas"] = list(shas)
        captured["timeout"] = timeout

    with patch("git_cli._fetch_commits_blobless", side_effect=fake_fetch), \
         patch("git_cli._run_git", return_value=""), \
         patch("git_cli._zip_working_tree", return_value=b"zip"), \
         patch("git_cli._get_changed_lines", return_value={"app.py": {"added_lines": [1], "all_lines": False}}):
        result = git_cli.sparse_clone_and_extract(
            git_url="https://example.com/r.git",
            start_sha="aaa",
            end_sha="bbb",
            prev_scan_sha="aaa",  # same as start on first follow-up scan edge cases
            start_files=["app.py"],
            end_files=["app.py"],
        )

    assert captured["git_url"] == "https://example.com/r.git"
    assert captured["shas"] == ["aaa", "bbb"]
    assert captured["timeout"] == 80
    assert result["start_zip"] == b"zip"
    assert result["end_zip"] == b"zip"
    assert result["added_lines"]["app.py"]["added_lines"] == [1]


def test_sparse_clone_and_extract_omits_empty_prev_scan_sha(monkeypatch, workspace_tmpdir):
    monkeypatch.setattr(git_cli, "IS_ISOLATED_LAMBDA", "1")
    captured = {}

    def fake_fetch(repo_dir, git_url, shas, timeout):
        captured["shas"] = list(shas)

    with patch("git_cli._fetch_commits_blobless", side_effect=fake_fetch), \
         patch("git_cli._run_git", return_value=""), \
         patch("git_cli._zip_working_tree", return_value=b"z"), \
         patch("git_cli._get_changed_lines", return_value={}):
        git_cli.sparse_clone_and_extract(
            git_url="https://example.com/r.git",
            start_sha="start",
            end_sha="end",
            prev_scan_sha="",
            start_files=["f.py"],
            end_files=["f.py"],
        )

    assert captured["shas"] == ["start", "end"]


def test_sparse_clone_and_extract_fetches_all_three_distinct_shas(monkeypatch, workspace_tmpdir):
    """When start, end and prev_scan are all different, the fetch refspec must
    include every one of them — missing prev_scan would make line-filtering
    diffs fall back to an incomplete object graph."""
    monkeypatch.setattr(git_cli, "IS_ISOLATED_LAMBDA", "1")
    captured = {}

    def fake_fetch(repo_dir, git_url, shas, timeout):
        captured["shas"] = list(shas)

    with patch("git_cli._fetch_commits_blobless", side_effect=fake_fetch) as fetch_mock, \
         patch("git_cli._run_git", return_value="") as run_git, \
         patch("git_cli._zip_working_tree", side_effect=[b"start-zip", b"end-zip"]), \
         patch("git_cli._get_changed_lines", return_value={"app.py": {"added_lines": [2], "all_lines": False}}) as diff_mock:
        result = git_cli.sparse_clone_and_extract(
            git_url="https://example.com/r.git",
            start_sha="sha_start",
            end_sha="sha_end",
            prev_scan_sha="sha_prev",
            start_files=["app.py"],
            end_files=["app.py"],
        )

    fetch_mock.assert_called_once()
    assert captured["shas"] == ["sha_start", "sha_end", "sha_prev"]

    # Checkouts and the line-filter diff must also target those same three shas.
    # _run_git takes its argv as a single list positional arg.
    checkout_shas = [
        argv[3]
        for call in run_git.call_args_list
        for argv in [call.args[0]]
        if len(argv) >= 4 and argv[0] == "-C" and argv[2] == "checkout"
    ]
    assert checkout_shas == ["sha_start", "sha_end"]
    diff_mock.assert_called_once()
    assert diff_mock.call_args.args[1:3] == ("sha_prev", "sha_end")
    assert result["start_zip"] == b"start-zip"
    assert result["end_zip"] == b"end-zip"


def test_sparse_clone_and_extract_requires_isolated_lambda(monkeypatch):
    monkeypatch.setattr(git_cli, "IS_ISOLATED_LAMBDA", "0")
    with pytest.raises(RuntimeError, match="IS_ISOLATED_LAMBDA=1"):
        git_cli.sparse_clone_and_extract(
            git_url="https://example.com/r.git",
            start_sha="a",
            end_sha="b",
            prev_scan_sha="a",
            start_files=["f.py"],
            end_files=["f.py"],
        )


def _init_bare_remote_with_commits(root, *file_snapshots):
    """Build a bare remote that serves filtered fetches by sha.

    Mirrors production remotes (GitHub/GitLab/etc.) that advertise
    uploadpack.allowFilter + allowReachableSHA1InWant.
    """
    source_dir, shas = _init_repo_with_commits(root, *file_snapshots)
    bare_dir = tempfile.mkdtemp(prefix="bare_", dir=root)
    # --template= avoids writing sandbox-blocked sample hooks.
    subprocess.run(
        ["git", "clone", "--quiet", "--bare", "--template=", source_dir, bare_dir],
        check=True, capture_output=True,
    )
    subprocess.run(
        ["git", "-C", bare_dir, "config", "uploadpack.allowFilter", "true"],
        check=True, capture_output=True,
    )
    subprocess.run(
        ["git", "-C", bare_dir, "config", "uploadpack.allowReachableSHA1InWant", "true"],
        check=True, capture_output=True,
    )
    return bare_dir, shas


def test_fetch_commits_blobless_lazy_checkout_from_local_remote(workspace_tmpdir):
    """End-to-end: filtered fetch registers a promisor remote and checkout
    can lazily materialize only the sparse-checked-out blobs.

    This is the behavior the speed-up path depends on — without promisor
    registration, checkout of real file content would fail.
    """
    bare_dir, shas = _init_bare_remote_with_commits(
        workspace_tmpdir,
        {"app.py": b"hello\n", "other.txt": b"ignore me\n"},
        {"app.py": b"hello\nworld\n", "other.txt": b"ignore me\n"},
    )
    sha1, sha2 = shas
    dest = tempfile.mkdtemp(prefix="dest_", dir=workspace_tmpdir)

    git_cli._fetch_commits_blobless(
        dest, bare_dir, [sha1, sha2], timeout=30,
    )

    # Filtered fetch must mark origin as a promisor remote (Git does this
    # automatically when --filter is passed; we assert the result).
    promisor = subprocess.run(
        ["git", "-C", dest, "config", "--get", "remote.origin.promisor"],
        check=True, capture_output=True, text=True,
    ).stdout.strip()
    assert promisor == "true"

    # No blobs yet — only commits/trees from the filtered pack.
    objects_before = subprocess.run(
        ["git", "-C", dest, "cat-file", "--batch-check", "--batch-all-objects"],
        check=True, capture_output=True, text=True,
    ).stdout
    blob_count_before = sum(
        1 for line in objects_before.splitlines()
        if len(line.split()) >= 2 and line.split()[1] == "blob"
    )
    assert blob_count_before == 0, objects_before

    git_cli._run_git(["-C", dest, "sparse-checkout", "init", "--no-cone"])
    git_cli._run_git(["-C", dest, "sparse-checkout", "set", "--no-cone", "--", "app.py"])
    git_cli._run_git(["-C", dest, "checkout", sha2], timeout=30)

    with open(os.path.join(dest, "app.py"), "rb") as fh:
        assert fh.read() == b"hello\nworld\n"
    # Unrequested path must stay out of the sparse working tree.
    assert not os.path.exists(os.path.join(dest, "other.txt"))

    added = git_cli._get_changed_lines(dest, sha1, sha2, file_list=["app.py"])
    assert added["app.py"]["added_lines"] == [2]


def test_sparse_clone_and_extract_grabs_data_from_all_three_shas(monkeypatch, workspace_tmpdir):
    """Production path: start / end / prev_scan are three distinct commits.

    Asserts the blobless fetch actually materializes all three commit objects
    in the working repo, then that start_zip / end_zip / added_lines each come
    from the right sha.
    """
    monkeypatch.setattr(git_cli, "IS_ISOLATED_LAMBDA", "1")

    # Three successive states of app.py:
    #   prev  -> "v1\n"
    #   start -> "v1\nv2\n"   (PR base / merge-base)
    #   end   -> "v1\nv2\nv3\n"
    bare_dir, shas = _init_bare_remote_with_commits(
        workspace_tmpdir,
        {"app.py": b"v1\n"},
        {"app.py": b"v1\nv2\n"},
        {"app.py": b"v1\nv2\nv3\n"},
    )
    sha_prev, sha_start, sha_end = shas
    assert len({sha_prev, sha_start, sha_end}) == 3

    real_fetch = git_cli._fetch_commits_blobless
    seen = {}

    def fetch_and_assert(repo_dir, git_url, fetch_shas, timeout):
        seen["shas"] = list(fetch_shas)
        real_fetch(repo_dir, git_url, fetch_shas, timeout)
        # Before sparse_clone's finally{} wipes the tempdir, confirm every
        # requested sha is a real commit object in that same repo.
        for sha in fetch_shas:
            obj_type = subprocess.run(
                ["git", "-C", repo_dir, "cat-file", "-t", sha],
                check=True, capture_output=True, text=True,
            ).stdout.strip()
            assert obj_type == "commit", sha

    with patch("git_cli._fetch_commits_blobless", side_effect=fetch_and_assert):
        result = git_cli.sparse_clone_and_extract(
            git_url=bare_dir,
            start_sha=sha_start,
            end_sha=sha_end,
            prev_scan_sha=sha_prev,
            start_files=["app.py"],
            end_files=["app.py"],
        )

    assert seen["shas"] == [sha_start, sha_end, sha_prev]

    with zipfile.ZipFile(io.BytesIO(result["start_zip"])) as zf:
        assert zf.read("app.py") == b"v1\nv2\n"
    with zipfile.ZipFile(io.BytesIO(result["end_zip"])) as zf:
        assert zf.read("app.py") == b"v1\nv2\nv3\n"

    # Line filtering diffs prev_scan (v1) → end (v1/v2/v3), so both new lines
    # since the previous scan are reported.
    assert result["added_lines"]["app.py"]["added_lines"] == [2, 3]
