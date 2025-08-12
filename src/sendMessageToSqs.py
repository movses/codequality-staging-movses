import os
import json
from typing import Optional, Dict, Any, Tuple, List
from dataclasses import dataclass
from enum import Enum

import boto3
from botocore.exceptions import ClientError, NoCredentialsError, EndpointConnectionError

from logger import logger as LOG


class Environment(Enum):
    """Environment enumeration for better type safety."""
    DEVELOPMENT = "development"
    STAGING = "staging"
    PRODUCTION = "production"


@dataclass
class SQSConfig:
    """Configuration for SQS queue URLs by environment."""
    development: str = "http://localhost:9000/go"
    staging: str = "https://sqs.eu-west-1.amazonaws.com/947098647156/codequality"
    production: str = "https://sqs.eu-west-1.amazonaws.com/881830977366/codequality"


@dataclass
class SQSMessageData:
    """Data structure for SQS message content."""
    sys_group_id: Optional[str]
    aikido_repo_id: Optional[str]
    scan_id: Optional[str]
    initiator: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None
    featureflags: Optional[Dict[str, Any]] = None
    encrypted_maven_settings_xml: Optional[str] = None
    start_commit_id: Optional[str] = None
    end_commit_id: Optional[str] = None
    changed_files: Optional[List[str]] = None
    codequality_default_rules: Optional[Dict[str, Any]] = None
    scm_type: Optional[str] = None
    scm_repo_uid: Optional[str] = None
    scm_repo_download_url: Optional[str] = None
    scm_read_token: Optional[str] = None
    skippable_directories: Optional[List[str]] = None
    git_url: Optional[str] = None
    commit_sha: Optional[str] = None
    scanners: Optional[List[str]] = None
    semgrep_rules: Optional[Dict[str, Any]] = None


# Constants
AWS_REGION = os.getenv("AWS_REGION")
SQS_CONFIG = SQSConfig()
REQUIRED_FIELDS = ["sys_group_id", "aikido_repo_id", "scan_id"]
OPTIONAL_FIELD_MAPPING = {
    'initiator': 'initiator',
    'metadata': 'metadata',
    'featureflags': 'featureflags',
    'encrypted_maven_settings_xml': 'encrypted_maven_settings_xml',
    'start_commit_id': 'start_commit_id',
    'end_commit_id': 'end_commit_id',
    'changed_files': 'changed_files',
    'codequality_default_rules': 'codequality_default_rules',
    'scm_type': 'scm_type',
    'scm_repo_uid': 'scm_repo_uid',
    'scm_repo_download_url': 'scm_repo_download_url',
    'scm_read_token': 'scm_read_token',
    'skippable_directories': 'skippable_directories',
    'git_url': 'git_url',
    'commit_sha': 'commit_sha',
    'scanners': 'scanners',
    'semgrep_rules': 'semgrep_rules',
}


def get_environment() -> Environment:
    """
    Get the current environment from NODE_ENV environment variable.

    Returns:
        Environment: The current environment enum value

    Raises:
        ValueError: If the environment is not supported
    """
    node_env = os.getenv('NODE_ENV', Environment.DEVELOPMENT.value)
    try:
        return Environment(node_env)
    except ValueError:
        raise ValueError(f"Unsupported environment: {node_env}")


def get_queue_url(environment: Environment) -> str:
    """
    Get the SQS queue URL for the given environment.

    Args:
        environment: The environment to get the queue URL for

    Returns:
        str: The SQS queue URL
    """
    return getattr(SQS_CONFIG, environment.value)


def validate_required_fields(data: Dict[str, Any]) -> List[str]:
    """
    Validate that all required fields are present and non-empty.

    Args:
        data: The data dictionary to validate

    Returns:
        List[str]: List of missing field names, empty if all fields are present
    """
    missing_fields = []
    for field in REQUIRED_FIELDS:
        value = data.get(field)
        if not value:  # None, empty string, empty list, etc.
            missing_fields.append(field)
    return missing_fields


def build_message_data(event: Dict[str, Any], s3_file_key: str) -> Dict[str, Any]:
    """
    Build the SQS message data from the event dictionary.

    Args:
        event: The event dictionary containing scan configuration and metadata

    Returns:
        Dict[str, Any]: The formatted message data for SQS
    """
    # Required fields
    data = {
        'sys_group_id': event.get('sys_group_id'),
        'aikido_repo_id': event.get('repo_id'),  # Note: different field name from event
        'scan_id': event.get('scan_id'),
        's3_file_key': s3_file_key,
    }

    # Add optional fields only if they exist and are not None
    for event_key, data_key in OPTIONAL_FIELD_MAPPING.items():
        value = event.get(event_key)
        if value is not None:
            data[data_key] = value

    return data


def create_sqs_client() -> boto3.client:
    """
    Create and return an SQS client.

    Returns:
        boto3.client: Configured SQS client
    """
    return boto3.client('sqs', region_name=AWS_REGION)


def log_success_response(response: Dict[str, Any], environment: Environment, queue_url: str) -> None:
    """
    Log the success response based on the environment.

    Args:
        response: The SQS response dictionary
        environment: The current environment
        queue_url: The queue URL that was used
    """
    message_id = response.get('MessageId', 'unknown')

    if environment == Environment.PRODUCTION:
        try:
            LOG.info(f"pushMessageToSqs.output: {json.dumps(response)}")
        except Exception:
            LOG.error(f"pushMessageToSqs.output: unable to log response: {response}")
    else:
        LOG.info(f"Message sent successfully to SQS queue: {queue_url}")
        LOG.info(f"Message ID: {message_id}")


def handle_sqs_error(error: Exception) -> Tuple[bool, str]:
    """
    Handle SQS-related errors and return appropriate error messages.

    Args:
        error: The exception that occurred

    Returns:
        Tuple[bool, str]: (False, error_message)
    """
    if isinstance(error, NoCredentialsError):
        error_msg = f"AWS credentials not found or invalid: {str(error)}"
        LOG.error(f"Authentication error: {error_msg}")
    elif isinstance(error, ClientError):
        error_code = error.response['Error']['Code']
        error_message = error.response['Error']['Message']
        error_msg = f"AWS SQS error ({error_code}): {error_message}"
        LOG.error(f"Client error: {error_msg}")
    elif isinstance(error, EndpointConnectionError):
        error_msg = f"Failed to connect to SQS endpoint: {str(error)}"
        LOG.error(f"Connection error: {error_msg}")
    elif isinstance(error, json.JSONDecodeError):
        error_msg = f"Failed to serialize message data to JSON: {str(error)}"
        LOG.error(f"Serialization error: {error_msg}")
    elif isinstance(error, ValueError):
        error_msg = f"Validation error: {str(error)}"
        LOG.error(f"Validation error: {error_msg}")
    else:
        error_msg = f"Unexpected error while sending message to SQS: {str(error)}"
        LOG.error(f"Unexpected error: {error_msg}")

    return False, error_msg


async def push_message_to_sqs(s3_file_key: str, event: Dict[str, Any]) -> Tuple[bool, str]:
    """
    Send a message to SQS queue for code quality analysis.

    Args:
        s3_file_key: Optional S3 file key for cached repository data (currently unused)
        event: Complete event structure containing scan configuration and metadata

    Returns:
        Tuple[bool, str]: (success_status, message)
        - success_status: True if message sent successfully, False otherwise
        - message: Success message or error description

    Raises:
        ValueError: If required fields are missing or environment is invalid
        NotImplementedError: If the environment is not supported

    Note:
        The s3_file_key parameter is currently unused but kept for API compatibility.
        The SQS message uses a specific field mapping from the event structure:
        - sys_group_id → event.get('sys_group_id')
        - aikido_repo_id → event.get('repo_id')
        - scan_id → event.get('scan_id')
        - Plus additional optional fields for code quality analysis
    """
    try:
        # Build message data from event
        data = build_message_data(event, s3_file_key)

        # Validate required fields
        missing_fields = validate_required_fields(data)
        if missing_fields:
            error_msg = f"Missing required fields: {missing_fields}"
            LOG.error(f"Validation failed: {error_msg}")
            return False, error_msg

        # Get environment and queue URL
        environment = get_environment()
        queue_url = get_queue_url(environment)

        # Create SQS client
        sqs = create_sqs_client()

        # Prepare SQS message parameters
        params = {
            'DelaySeconds': 0,
            'MessageBody': json.dumps(data),
            'QueueUrl': queue_url,
        }

        # Log attempt to send message
        LOG.info(f"Attempting to send message to SQS queue: {queue_url}")
        LOG.debug(f"Message data: {json.dumps(data, default=str)}")

        # Send message to SQS
        response = sqs.send_message(**params)

        # Log success response
        log_success_response(response, environment, queue_url)

        # Return success
        message_id = response.get('MessageId', 'unknown')
        success_msg = f"Message sent successfully to SQS queue. Message ID: {message_id}"
        return True, success_msg

    except (ValueError, NotImplementedError):
        # Re-raise configuration and validation errors
        raise
    except Exception as e:
        # Handle all other errors
        return handle_sqs_error(e)
