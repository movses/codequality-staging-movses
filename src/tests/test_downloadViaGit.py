import io
import unittest
import zipfile
from unittest.mock import patch, Mock
import requests
from downloadViaGit import (
    with_retry_on_error,
    download_repository_specific_files_for_start_and_end_commits,
    bitbucket_server_get_repo_contents_for_ref,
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


class TestSparseCloneFallbackLog(unittest.TestCase):
    _params = {
        "scm_type": "github",
        "scm_repo_url": "https://example.com/repo.git",
        "changed_files_for_start_commit": ["src/app.py"],
        "changed_files_for_end_commit": ["src/app.py"],
        "start_commit_sha": "aaa",
        "commit_sha": "bbb",
    }

    @patch("downloadViaGit.IS_ISOLATED_LAMBDA", "1")
    @patch("downloadViaGit.LOG.error")
    @patch("downloadViaGit._download_start_and_end_commit_files_via_api")
    @patch("downloadViaGit._download_via_sparse_clone")
    def test_reports_when_sparse_clone_fails_and_fallback_succeeds(
        self, sparse_clone, api_download, log_error
    ):
        sparse_clone.side_effect = RuntimeError("auth failed")
        api_download.return_value = (
            _make_zip({"src/app.py": b"old"}),
            _make_zip({"src/app.py": b"x"}),
        )

        download_repository_specific_files_for_start_and_end_commits(self._params)

        log_error.assert_any_call("Sparse clone failed; API fallback succeeded")

    @patch("downloadViaGit.IS_ISOLATED_LAMBDA", "1")
    @patch("downloadViaGit.LOG.error")
    @patch("downloadViaGit._download_start_and_end_commit_files_via_api")
    @patch("downloadViaGit._download_via_sparse_clone")
    def test_skips_log_when_fallback_zips_are_empty(
        self, sparse_clone, api_download, log_error
    ):
        sparse_clone.side_effect = RuntimeError("auth failed")
        api_download.return_value = (_make_zip({".aikido": b"x"}), _make_zip({}))

        download_repository_specific_files_for_start_and_end_commits(self._params)

        self.assertNotIn(
            "Sparse clone failed; API fallback succeeded",
            [call.args[0] for call in log_error.call_args_list],
        )

    @patch("downloadViaGit.IS_ISOLATED_LAMBDA", "1")
    @patch("downloadViaGit.LOG.error")
    @patch("downloadViaGit._download_start_and_end_commit_files_via_api")
    @patch("downloadViaGit._download_via_sparse_clone")
    def test_skips_log_when_fallback_also_fails(
        self, sparse_clone, api_download, log_error
    ):
        sparse_clone.side_effect = RuntimeError("auth failed")
        api_download.side_effect = RuntimeError("api down")

        with self.assertRaises(RuntimeError):
            download_repository_specific_files_for_start_and_end_commits(self._params)

        self.assertNotIn(
            "Sparse clone failed; API fallback succeeded",
            [call.args[0] for call in log_error.call_args_list],
        )

    @patch("downloadViaGit.IS_ISOLATED_LAMBDA", "1")
    @patch("downloadViaGit.LOG.error")
    @patch("downloadViaGit._download_via_sparse_clone")
    def test_skips_log_when_sparse_clone_succeeds(self, sparse_clone, log_error):
        sparse_clone.return_value = (_make_zip({}), _make_zip({"src/app.py": b"x"}))

        download_repository_specific_files_for_start_and_end_commits(self._params)

        log_error.assert_not_called()


class TestBitbucketServerContents(unittest.TestCase):
    @patch("downloadViaGit.requests.get")
    def test_uses_project_key_from_repo_uid_not_org_id(self, mock_get):
        mock_get.return_value = Mock(content=b"data")

        bitbucket_server_get_repo_contents_for_ref(
            "token", "https://bb.example.com", "AT-AT", "CY/java-goof", "iac/main.tf", "abc123"
        )

        url = mock_get.call_args.args[0]
        self.assertEqual(url, "https://bb.example.com/rest/api/1.0/projects/CY/repos/java-goof/raw/iac/main.tf")
        self.assertEqual(mock_get.call_args.kwargs["params"], {"at": "abc123"})

    @patch("downloadViaGit.requests.get")
    def test_falls_back_to_org_id_when_repo_uid_has_no_project(self, mock_get):
        mock_get.return_value = Mock(content=b"data")

        bitbucket_server_get_repo_contents_for_ref(
            "token", "https://bb.example.com", "CY", "java-goof", "main.tf", "abc123"
        )

        url = mock_get.call_args.args[0]
        self.assertEqual(url, "https://bb.example.com/rest/api/1.0/projects/CY/repos/java-goof/raw/main.tf")

    @patch("downloadViaGit.requests.get")
    def test_500_for_aikido_file_is_treated_as_404_and_not_retried(self, mock_get):
        mock_get.return_value = Mock(status_code=500, content=b"")

        result = with_retry_on_error(lambda: bitbucket_server_get_repo_contents_for_ref(
            "token", "https://bb.example.com", "CY", "CY/java-goof", ".aikido", "abc123"
        ), max_attempts=3, backoff_ms=1, ignore_http_404=True)

        self.assertIsNone(result)
        self.assertEqual(mock_get.call_count, 1)

    @patch("downloadViaGit.requests.get")
    def test_500_for_other_file_is_still_raised(self, mock_get):
        response = Mock(status_code=500, content=b"")
        response.raise_for_status.side_effect = requests.HTTPError(response=Mock(status_code=500))
        mock_get.return_value = response

        with self.assertRaises(requests.HTTPError) as ctx:
            bitbucket_server_get_repo_contents_for_ref(
                "token", "https://bb.example.com", "CY", "CY/java-goof", "main.tf", "abc123"
            )
        self.assertEqual(ctx.exception.response.status_code, 500)


if __name__ == "__main__":
    unittest.main()
