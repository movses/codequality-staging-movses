import pytest
from unittest.mock import Mock, patch

from sendMessageToSqs import (
    Environment,
    SQSConfig,
    get_environment,
    get_queue_url,
    validate_required_fields,
    build_message_data,
    handle_sqs_error,
    push_message_to_sqs,
)


class TestEnvironment:
    """Test cases for Environment enum."""

    def test_environment_values(self):
        """Test that environment enum has correct values."""
        assert Environment.DEVELOPMENT.value == "development"
        assert Environment.STAGING.value == "staging"
        assert Environment.PRODUCTION.value == "production"


class TestSQSConfig:
    """Test cases for SQSConfig dataclass."""

    def test_sqs_config_defaults(self):
        """Test that SQSConfig has correct default values."""
        config = SQSConfig()
        assert "localhost:9000" in config.development
        assert "947098647156" in config.staging
        assert "881830977366" in config.production


class TestUtilityFunctions:
    """Test cases for utility functions."""

    @patch('sendMessageToSqs.os.getenv')
    def test_get_environment_development(self, mock_getenv):
        """Test getting development environment."""
        mock_getenv.return_value = "development"
        env = get_environment()
        assert env == Environment.DEVELOPMENT

    @patch('sendMessageToSqs.os.getenv')
    def test_get_environment_invalid(self, mock_getenv):
        """Test getting invalid environment raises ValueError."""
        mock_getenv.return_value = "invalid_env"
        with pytest.raises(ValueError, match="Unsupported environment"):
            get_environment()

    def test_get_queue_url(self):
        """Test getting queue URL for different environments."""
        dev_url = get_queue_url(Environment.DEVELOPMENT)
        staging_url = get_queue_url(Environment.STAGING)
        prod_url = get_queue_url(Environment.PRODUCTION)

        assert "localhost" in dev_url
        assert "947098647156" in staging_url
        assert "881830977366" in prod_url

    def test_validate_required_fields_all_present(self):
        """Test validation when all required fields are present."""
        data = {
            'sys_group_id': 'test_group',
            'aikido_repo_id': 'test_repo',
            'scan_id': 'test_scan'
        }
        missing = validate_required_fields(data)
        assert missing == []

    def test_validate_required_fields_missing(self):
        """Test validation when required fields are missing."""
        data = {
            'sys_group_id': 'test_group',
            'aikido_repo_id': '',  # Empty string
            'scan_id': None  # None value
        }
        missing = validate_required_fields(data)
        assert 'aikido_repo_id' in missing
        assert 'scan_id' in missing
        assert len(missing) == 2

    def test_build_message_data_required_only(self):
        """Test building message data with only required fields."""
        event = {
            'sys_group_id': 'test_group',
            'repo_id': 'test_repo',
            'scan_id': 'test_scan'
        }
        data = build_message_data(event)

        assert data['sys_group_id'] == 'test_group'
        assert data['aikido_repo_id'] == 'test_repo'
        assert data['scan_id'] == 'test_scan'
        assert len(data) == 3  # Only required fields

    def test_build_message_data_with_optional(self):
        """Test building message data with optional fields."""
        event = {
            'sys_group_id': 'test_group',
            'repo_id': 'test_repo',
            'scan_id': 'test_scan',
            'initiator': 'test_user',
            'metadata': {'key': 'value'},
            'none_field': None  # Should be ignored
        }
        data = build_message_data(event)

        assert data['sys_group_id'] == 'test_group'
        assert data['aikido_repo_id'] == 'test_repo'
        assert data['scan_id'] == 'test_scan'
        assert data['initiator'] == 'test_user'
        assert data['metadata'] == {'key': 'value'}
        assert 'none_field' not in data  # None values should be excluded


class TestErrorHandling:
    """Test cases for error handling functions."""

    def test_handle_sqs_error_no_credentials(self):
        """Test handling NoCredentialsError."""
        from botocore.exceptions import NoCredentialsError
        error = NoCredentialsError()
        success, msg = handle_sqs_error(error)

        assert not success
        assert "AWS credentials not found" in msg

    def test_handle_sqs_error_client_error(self):
        """Test handling ClientError."""
        from botocore.exceptions import ClientError
        error = ClientError(
            error_response={'Error': {'Code': 'TestError', 'Message': 'Test message'}},
            operation_name='test'
        )
        success, msg = handle_sqs_error(error)

        assert not success
        assert "AWS SQS error (TestError)" in msg

    def test_handle_sqs_error_generic(self):
        """Test handling generic exceptions."""
        error = Exception("Test exception")
        success, msg = handle_sqs_error(error)

        assert not success
        assert "Unexpected error" in msg


class TestMainFunction:
    """Test cases for the main push_message_to_sqs function."""

    @patch('sendMessageToSqs.create_sqs_client')
    @patch('sendMessageToSqs.get_environment')
    @patch('sendMessageToSqs.get_queue_url')
    @patch('sendMessageToSqs.log_success_response')
    async def test_push_message_success(self, mock_log, mock_get_url, mock_get_env, mock_create_client):
        """Test successful message push."""
        # Setup mocks
        mock_env = Environment.DEVELOPMENT
        mock_get_env.return_value = mock_env
        mock_get_url.return_value = "http://localhost:9000/go"

        mock_sqs = Mock()
        mock_response = {'MessageId': 'test-message-id'}
        mock_sqs.send_message.return_value = mock_response
        mock_create_client.return_value = mock_sqs

        # Test data
        event = {
            'sys_group_id': 'test_group',
            'repo_id': 'test_repo',
            'scan_id': 'test_scan'
        }

        # Call function
        success, msg = await push_message_to_sqs(None, event)

        # Assertions
        assert success
        assert "Message sent successfully" in msg
        assert "test-message-id" in msg

        # Verify mocks were called correctly
        mock_sqs.send_message.assert_called_once()
        mock_log.assert_called_once_with(mock_response, mock_env, "http://localhost:9000/go")

    async def test_push_message_missing_fields(self):
        """Test message push with missing required fields."""
        event = {
            'sys_group_id': 'test_group',
            # Missing repo_id and scan_id
        }

        success, msg = await push_message_to_sqs(None, event)

        assert not success
        assert "Missing required fields" in msg
        assert "aikido_repo_id" in msg
        assert "scan_id" in msg


if __name__ == "__main__":
    # Run basic tests
    print("Running basic tests...")

    # Test environment enum
    env = Environment.DEVELOPMENT
    print(f"Environment: {env.value}")

    # Test SQS config
    config = SQSConfig()
    print(f"Development URL: {config.development}")

    # Test field validation
    test_data = {
        'sys_group_id': 'test',
        'aikido_repo_id': 'test',
        'scan_id': 'test'
    }
    missing = validate_required_fields(test_data)
    print(f"Missing fields: {missing}")

    print("All basic tests passed!")
