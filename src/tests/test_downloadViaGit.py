import io
import unittest
import zipfile
from unittest.mock import patch, Mock
import requests
from downloadViaGit import (
    with_retry_on_error,
    _expected_non_aikido_files,
    _non_aikido_files_in_zip,
    _report_if_sparse_clone_and_fallback_failed,
    download_repository_specific_files_for_start_and_end_commits,
)
from urllib3.exceptions import MaxRetryError


def failing_request_factory(failures: int, success_response: bytes, should_be_max_retry_error: bool = False):
    """Creates a mock side effect that fails the first `failures` times, then succeeds."""
    attempts = 0

    def side_effect(*args, **kwargs):
        nonlocal attempts
        response = Mock()
        response.content = success_response  # Always set content
        print(f"Attempt {attempts + 1}")
        if attempts < failures:
            attempts += 1
            print("Failure")
            if should_be_max_retry_error:
                raise MaxRetryError("http://example.com", "GET", "ConnectionError")
            raise requests.HTTPError(response=Mock(status_code=500))
        else:
            print("Success")
            response.raise_for_status.side_effect = None
        return response

    return side_effect


class TestRetryMechanism(unittest.TestCase):
    @patch("requests.get")
    def test_with_retry_on_error(self, mock_get):
        mock_get.side_effect = failing_request_factory(3, b"successful response")

        result = with_retry_on_error(lambda: requests.get("http://example.com").content, max_attempts=5, backoff_ms=20)

        self.assertEqual(result, b"successful response")
        self.assertEqual(mock_get.call_count, 4)  # 3 failures + 1 success

    @patch("requests.get")
    def test_with_retry_on_error_max_retry_error(self, mock_get):
        mock_get.side_effect = failing_request_factory(3, b"successful response", should_be_max_retry_error=True)

        result = with_retry_on_error(lambda: requests.get("http://example.com").content, max_attempts=5, backoff_ms=20)

        self.assertEqual(result, b"successful response")
        self.assertEqual(mock_get.call_count, 4)


def _make_zip(files: dict) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        for name, content in files.items():
            zf.writestr(name, content)
    return buf.getvalue()


class TestSparseCloneFallbackSentry(unittest.TestCase):
    def test_expected_files_exclude_aikido_and_blacklist(self):
        params = {
            "changed_files_for_start_commit": ["src/app.py", ".aikido", "logo.png"],
            "changed_files_for_end_commit": ["src/app.py", "src/new.py"],
        }
        self.assertEqual(_expected_non_aikido_files(params), ["src/app.py", "src/new.py"])

    def test_expected_files_use_changed_files_when_start_end_missing(self):
        params = {"changed_files": ["a.py", ".aikido"]}
        self.assertEqual(_expected_non_aikido_files(params), ["a.py"])

    def test_zip_ignores_aikido_and_empty(self):
        self.assertEqual(_non_aikido_files_in_zip(None), [])
        self.assertEqual(_non_aikido_files_in_zip(_make_zip({".aikido": b"x"})), [])
        self.assertEqual(_non_aikido_files_in_zip(_make_zip({"src/a.py": b"x"})), ["src/a.py"])

    @patch("downloadViaGit.sentry_sdk.capture_exception")
    def test_reports_when_expected_files_missing(self, capture_exception):
        _report_if_sparse_clone_and_fallback_failed(
            {"changed_files": ["src/app.py"], "scm_type": "github"},
            _make_zip({".aikido": b"cfg"}),
            _make_zip({}),
        )
        capture_exception.assert_called_once()
        self.assertIsInstance(capture_exception.call_args[0][0], RuntimeError)

    @patch("downloadViaGit.sentry_sdk.capture_exception")
    def test_skips_when_fallback_downloaded_a_file(self, capture_exception):
        _report_if_sparse_clone_and_fallback_failed(
            {"changed_files": ["src/app.py"]},
            _make_zip({}),
            _make_zip({"src/app.py": b"print(1)"}),
        )
        capture_exception.assert_not_called()

    @patch("downloadViaGit.sentry_sdk.capture_exception")
    def test_skips_when_only_aikido_was_expected(self, capture_exception):
        _report_if_sparse_clone_and_fallback_failed(
            {"changed_files": [".aikido"]},
            _make_zip({}),
            _make_zip({}),
        )
        capture_exception.assert_not_called()

    @patch("downloadViaGit.IS_ISOLATED_LAMBDA", "1")
    @patch("downloadViaGit.sentry_sdk.capture_exception")
    @patch("downloadViaGit._download_start_and_end_commit_files_via_api")
    @patch("downloadViaGit._download_via_sparse_clone")
    def test_main_reports_when_sparse_clone_and_fallback_empty(
        self, sparse_clone, api_download, capture_exception
    ):
        sparse_clone.side_effect = RuntimeError("auth failed")
        api_download.return_value = (_make_zip({".aikido": b"x"}), _make_zip({}))
        params = {
            "scm_type": "github",
            "scm_repo_url": "https://example.com/repo.git",
            "codequality_github_sparse_clone": True,
            "changed_files_for_start_commit": ["src/app.py"],
            "changed_files_for_end_commit": ["src/app.py"],
            "start_commit_sha": "aaa",
            "commit_sha": "bbb",
        }

        download_repository_specific_files_for_start_and_end_commits(params)

        capture_exception.assert_called_once()

    @patch("downloadViaGit.IS_ISOLATED_LAMBDA", "1")
    @patch("downloadViaGit.sentry_sdk.capture_exception")
    @patch("downloadViaGit._download_start_and_end_commit_files_via_api")
    @patch("downloadViaGit._download_via_sparse_clone")
    def test_main_skips_sentry_when_fallback_has_files(
        self, sparse_clone, api_download, capture_exception
    ):
        sparse_clone.side_effect = RuntimeError("auth failed")
        api_download.return_value = (_make_zip({}), _make_zip({"src/app.py": b"x"}))
        params = {
            "scm_type": "github",
            "scm_repo_url": "https://example.com/repo.git",
            "codequality_github_sparse_clone": True,
            "changed_files_for_start_commit": ["src/app.py"],
            "changed_files_for_end_commit": ["src/app.py"],
            "start_commit_sha": "aaa",
            "commit_sha": "bbb",
        }

        download_repository_specific_files_for_start_and_end_commits(params)

        capture_exception.assert_not_called()

    @patch("downloadViaGit.IS_ISOLATED_LAMBDA", "1")
    @patch("downloadViaGit.sentry_sdk.capture_exception")
    @patch("downloadViaGit._download_start_and_end_commit_files_via_api")
    @patch("downloadViaGit._download_via_sparse_clone")
    def test_main_reports_when_api_fallback_raises(
        self, sparse_clone, api_download, capture_exception
    ):
        sparse_clone.side_effect = RuntimeError("auth failed")
        api_download.side_effect = RuntimeError("api down")
        params = {
            "scm_type": "github",
            "scm_repo_url": "https://example.com/repo.git",
            "codequality_github_sparse_clone": True,
            "changed_files_for_start_commit": ["src/app.py"],
            "changed_files_for_end_commit": ["src/app.py"],
            "start_commit_sha": "aaa",
            "commit_sha": "bbb",
        }

        with self.assertRaises(RuntimeError):
            download_repository_specific_files_for_start_and_end_commits(params)

        capture_exception.assert_called_once()


if __name__ == "__main__":
    unittest.main()
