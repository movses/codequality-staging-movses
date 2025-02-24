import unittest
from unittest.mock import patch, Mock
import requests
from downloadViaGit import with_retry_on_error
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
        
        result = with_retry_on_error(lambda: requests.get("http://example.com").content, max_attempts = 5, backoff_ms = 20)
        
        self.assertEqual(result, b"successful response")
        self.assertEqual(mock_get.call_count, 4)  # 3 failures + 1 success

    @patch("requests.get")
    def test_with_retry_on_error_max_retry_error(self, mock_get):
        mock_get.side_effect = failing_request_factory(3, b"successful response", should_be_max_retry_error = True)
        
        result = with_retry_on_error(lambda: requests.get("http://example.com").content, max_attempts = 5, backoff_ms = 20)

        self.assertEqual(result, b"successful response")
        self.assertEqual(mock_get.call_count, 4)

if __name__ == "__main__":
    unittest.main()
