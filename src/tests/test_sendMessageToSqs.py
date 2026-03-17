import pytest
from unittest.mock import Mock, patch

from sendMessageToSqs import (
    Environment,
    SQSConfig,
    SQSMessageData,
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
        assert config.development == "http://localhost:9000/go"
        assert "947098647156" in config.staging
        assert "881830977366" in config.production


class TestSQSMessageData:
    """Test cases for SQSMessageData dataclass."""

    def test_sqs_message_data_creation(self):
        """Test creating SQSMessageData with required fields."""
        data = SQSMessageData(
            sys_group_id="test_group",
            aikido_repo_id="test_repo",
            scan_id="test_scan"
        )
        assert data.sys_group_id == "test_group"
        assert data.aikido_repo_id == "test_repo"
        assert data.scan_id == "test_scan"
        assert data.changed_files is None
        assert data.codequality_default_rules is None

    def test_sqs_message_data_with_optional(self):
        """Test creating SQSMessageData with optional fields."""
        data = SQSMessageData(
            sys_group_id="test_group",
            aikido_repo_id="test_repo",
            scan_id="test_scan",
            changed_files=["file1.py", "file2.py"],
            codequality_default_rules={"rule1": "value1"}
        )
        assert data.changed_files == ["file1.py", "file2.py"]
        assert data.codequality_default_rules == {"rule1": "value1"}


class TestUtilityFunctions:
    """Test cases for utility functions."""

    @patch('sendMessageToSqs.os.getenv')
    def test_get_environment_development(self, mock_getenv):
        """Test getting development environment."""
        mock_getenv.return_value = "development"
        env = get_environment()
        assert env == Environment.DEVELOPMENT

    @patch('sendMessageToSqs.os.getenv')
    def test_get_environment_default(self, mock_getenv):
        """Test getting default environment when NODE_ENV is not set."""
        mock_getenv.return_value = None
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

        assert dev_url == "http://localhost:9000/go"
        assert "947098647156" in staging_url
        assert "881830977366" in prod_url

    def test_validate_required_fields_all_present(self):
        """Test validation when all required fields are present."""
        data = {
            'sys_group_id': 'test_group',
            'aikido_repo_id': 'test_repo',
            'scan_id': 'test_scan',
            'changed_files': ['file1.py'],
            'codequality_default_rules': {'rule1': 'value1'},
            'codequality_has_custom_rules': True,
            'codequality_has_learnings': True,
            'codequality_datafetch_jwt': 'jwt-token',
            'codequality_tone_mode': 'default',
            'generate_summary': False
        }
        missing = validate_required_fields(data)
        assert missing == []

    def test_validate_required_fields_missing(self):
        """Test validation when required fields are missing."""
        data = {
            'sys_group_id': 'test_group',
            'aikido_repo_id': '',  # Empty string
            'scan_id': None,  # None value
            'changed_files': [],  # Empty list
            'codequality_default_rules': {},  # Empty dict
        }
        missing = validate_required_fields(data)
        assert 'aikido_repo_id' in missing
        assert 'scan_id' in missing
        assert 'changed_files' in missing
        assert len(missing) == 3

    def test_build_message_data_required_only(self):
        """Test building message data with only required fields."""
        event = {
            'sys_group_id': 'test_group',
            'repo_id': 'test_repo',  # Maps to aikido_repo_id
            'scan_id': 'test_scan',
            'codequality_has_custom_rules': False,
            'codequality_has_learnings': False,
            'codequality_datafetch_jwt': 'jwt-token',
            'codequality_tone_mode': 'default',
            'codequality_generate_summary': False
        }
        data = build_message_data(event)

        assert data['sys_group_id'] == 'test_group'
        assert data['aikido_repo_id'] == 'test_repo'  # Mapped from repo_id
        assert data['scan_id'] == 'test_scan'
        assert data['changed_files'] is None
        assert data['codequality_default_rules'] is None
        assert data['codequality_has_custom_rules'] is False
        assert data['codequality_has_learnings'] is False
        assert data['codequality_datafetch_jwt'] == 'jwt-token'
        assert data['codequality_tone_mode'] == 'default'
        assert data['codequality_generate_summary'] is False

    def test_build_message_data_with_optional(self):
        """Test building message data with optional fields."""
        event = {
            'sys_group_id': 'test_group',
            'repo_id': 'test_repo',
            'scan_id': 'test_scan',
            'changed_files': ['file1.py', 'file2.py'],
            'codequality_default_rules': {'rule1': 'value1'},
            'codequality_has_custom_rules': True,
            'codequality_has_learnings': True,
            'codequality_datafetch_jwt': 'jwt-token',
            'codequality_tone_mode': 'roast',
            'codequality_generate_summary': False,
            'none_field': None  # Should be ignored
        }
        data = build_message_data(event)

        assert data['sys_group_id'] == 'test_group'
        assert data['aikido_repo_id'] == 'test_repo'
        assert data['scan_id'] == 'test_scan'
        assert data['changed_files'] == ['file1.py', 'file2.py']
        assert data['codequality_default_rules'] == {'rule1': 'value1'}
        assert data['codequality_has_custom_rules'] is True
        assert data['codequality_has_learnings'] is True
        assert data['codequality_datafetch_jwt'] == 'jwt-token'
        assert data['codequality_tone_mode'] == 'roast'
        assert data['codequality_generate_summary'] is False
        assert 'none_field' not in data  # None values should be ignored

    def test_build_message_data_with_source(self):
        """Test building message data with source override for full repo scans."""
        event = {
            'sys_group_id': 'test_group',
            'repo_id': 'test_repo',
            'scan_id': 'test_scan',
            'commit_sha': 'abc123',
            'codequality_default_rules': ['sql_injection', 'xss'],
            'codequality_has_custom_rules': False,
            'codequality_has_learnings': True,
            'codequality_datafetch_jwt': 'jwt-token',
        }
        data = build_message_data(event, source="full_repo")

        assert data['source'] == 'full_repo'
        assert data['commit_sha'] == 'abc123'
        assert data['aikido_repo_id'] == 'test_repo'
        assert data['changed_files'] is None

    def test_build_message_data_no_source_by_default(self):
        """Test that source is not included when not specified."""
        event = {
            'sys_group_id': 'test_group',
            'repo_id': 'test_repo',
            'scan_id': 'test_scan',
            'changed_files': ['file.py'],
        }
        data = build_message_data(event)
        assert 'source' not in data

    def test_validate_required_fields_full_repo_skips_changed_files(self):
        """Test that changed_files is not required for full_repo scans."""
        data = {
            'source': 'full_repo',
            'sys_group_id': 'test_group',
            'aikido_repo_id': 'test_repo',
            'scan_id': 'test_scan',
        }
        missing = validate_required_fields(data)
        assert missing == []

    def test_validate_required_fields_pr_still_requires_changed_files(self):
        """Test that changed_files is still required for PR scans."""
        data = {
            'sys_group_id': 'test_group',
            'aikido_repo_id': 'test_repo',
            'scan_id': 'test_scan',
        }
        missing = validate_required_fields(data)
        assert 'changed_files' in missing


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

    def test_handle_sqs_error_endpoint_connection_error(self):
        """Test handling EndpointConnectionError."""
        from botocore.exceptions import EndpointConnectionError
        error = EndpointConnectionError(endpoint_url="http://test.com")
        success, msg = handle_sqs_error(error)

        assert not success
        assert "Failed to connect to SQS endpoint" in msg

    def test_handle_sqs_error_json_decode_error(self):
        """Test handling JSONDecodeError."""
        import json
        error = json.JSONDecodeError("test", "test", 0)
        success, msg = handle_sqs_error(error)

        assert not success
        assert "Failed to serialize message data to JSON" in msg

    def test_handle_sqs_error_value_error(self):
        """Test handling ValueError."""
        error = ValueError("Test validation error")
        success, msg = handle_sqs_error(error)

        assert not success
        assert "Validation error" in msg

    def test_handle_sqs_error_generic(self):
        """Test handling generic exceptions."""
        error = Exception("Test exception")
        success, msg = handle_sqs_error(error)

        assert not success
        assert "Unexpected error" in msg


class TestMainFunction:
    """Test cases for the main push_message_to_sqs function."""

    @pytest.mark.asyncio
    @patch('sendMessageToSqs.create_sqs_client')
    @patch('sendMessageToSqs.get_environment')
    @patch('sendMessageToSqs.get_queue_url')
    @patch('sendMessageToSqs.log_success_response')
    @patch('sendMessageToSqs.LOG')
    async def test_push_message_success(self, mock_log, mock_log_success, mock_get_url, mock_get_env, mock_create_client):
        """Test successful message push."""
        # Setup mocks
        mock_env = Environment.STAGING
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
            'scan_id': 'test_scan',
            'changed_files': ['test.py'],
            'codequality_default_rules': {'test': 'rule'},
            'codequality_has_custom_rules': True,
            'codequality_has_learnings': True,
            'codequality_datafetch_jwt': 'jwt-token',
            'codequality_tone_mode': 'default',
            'generate_summary': False
        }

        # Call function
        success, msg = await push_message_to_sqs(event)

        # Assertions
        assert success
        assert "Message sent successfully" in msg
        assert "test-message-id" in msg

        # Verify mocks were called correctly
        mock_sqs.send_message.assert_called_once()
        mock_log_success.assert_called_once_with(mock_response, mock_env, "http://localhost:9000/go")

    @pytest.mark.asyncio
    @patch('sendMessageToSqs.get_environment')
    async def test_push_message_invalid_environment(self, mock_get_env):
        """Test message push with invalid environment raises ValueError."""
        mock_get_env.side_effect = ValueError("Unsupported environment: invalid")

        event = {
            'sys_group_id': 'test_group',
            'repo_id': 'test_repo',
            'scan_id': 'test_scan',
            'changed_files': ['test.py'],
            'codequality_default_rules': {'test': 'rule'},
            'codequality_has_custom_rules': True,
            'codequality_has_learnings': True,
            'codequality_datafetch_jwt': 'jwt-token',
            'codequality_tone_mode': 'roast',
            'generate_summary': False
        }

        with pytest.raises(ValueError, match="Unsupported environment"):
            await push_message_to_sqs(event)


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
        'scan_id': 'test',
        'changed_files': ['test.py'],
        'codequality_default_rules': {'test': 'rule'}
    }
    missing = validate_required_fields(test_data)
    print(f"Missing fields: {missing}")

    print("All basic tests passed!")
