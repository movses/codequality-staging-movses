import os
import json
from typing import Optional, Dict, Any, Tuple, List
from dataclasses import dataclass
from enum import Enum
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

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
    # Note: in development we do NOT use SQS; we invoke the local codequality lambda via HTTP.
    development: str = "http://localhost:9000/go"
    staging: str = "https://sqs.eu-west-1.amazonaws.com/947098647156/codequality"
    # Use a region placeholder for production so we can substitute AWS_REGION at runtime.
    production: str = "https://sqs.{region}.amazonaws.com/881830977366/codequality"


@dataclass
class SQSMessageData:
    """Data structure for SQS message content."""
    sys_group_id: Optional[str]
    aikido_repo_id: Optional[str]
    scan_id: Optional[str]
    changed_files: Optional[List[str]] = None
    codequality_generate_summary: Optional[bool] = False
    codequality_default_rules: Optional[Dict[str, Any]] = None
    codequality_has_custom_rules: Optional[bool] = False
    codequality_has_learnings: Optional[bool] = False
    codequality_datafetch_jwt: Optional[str] = None
    codequality_tone_mode: Optional[str] = None


# Constants
AWS_REGION = os.getenv("AWS_REGION")
SQS_CONFIG = SQSConfig()

# In local dev we call codequality via Lambda Runtime HTTP API instead of SQS
LOCAL_CODEQUALITY_INVOKE_URL = os.getenv(
    "LOCAL_CODEQUALITY_INVOKE_URL",
    "http://host.docker.internal:9004/2015-03-31/functions/function/invocations",
)

MESSAGE_FIELDS = [
    "sys_group_id",
    "aikido_repo_id",
    "scan_id",
    # "codequality_default_rules", # default_rules may be an empty list when only custom rules are being used.
]

ISOLATED_CODEQUALITY_FLAG = "codequality_isolated_lambda"
ISOLATED_CODEQUALITY_FUNCTION = "codequality-isolated"


def get_environment() -> Environment:
    """
    Get the current environment from NODE_ENV environment variable.

    Returns:
        Environment: The current environment enum value

    Raises:
        ValueError: If the environment is not supported
    """
    node_env = os.getenv('NODE_ENV')
    if node_env is None:
        return Environment.DEVELOPMENT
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
    url_template = getattr(SQS_CONFIG, environment.value)

    if environment == Environment.PRODUCTION:
        # Use AWS_REGION when available, otherwise fall back to a sensible default.
        region = AWS_REGION or "eu-west-1"
        try:
            return url_template.format(region=region)
        except Exception:
            LOG.warning(f"Failed to format production SQS URL with region '{region}', returning raw URL template.")
            return url_template

    return url_template


def validate_required_fields(data: Dict[str, Any]) -> List[str]:
    """
    Validate that all required fields are present and non-empty.

    Args:
        data: The data dictionary to validate

    Returns:
        List[str]: List of missing field names, empty if all fields are present
    """
    missing_fields = []
    for field in MESSAGE_FIELDS:
        value = data.get(field)
        if not value:  # None, empty string, empty list, etc.
            missing_fields.append(field)
    return missing_fields


def build_message_data(event: Dict[str, Any]) -> Dict[str, Any]:
    """
    Build the SQS message data from the event dictionary.

    Args:
        event: The event dictionary containing scan configuration and metadata

    Returns:
        Dict[str, Any]: The formatted message data for SQS
    """

    data = {
        'source': event.get('source', 'pr'),
        'sys_group_id': event.get('sys_group_id'),
        'aikido_repo_id': event.get('repo_id'),
        'scan_id': event.get('scan_id'),
        'changed_files': event.get('changed_files'),
        'candidate_caches_per_file': event.get('candidate_caches_per_file'),
        'scm_type': event.get('scm_type'),
        'scm_repo_uid': event.get('scm_repo_uid'),
        'added_lines_since_latest_scan': event.get('added_lines_since_latest_scan'),
        'previous_codequality_scan_id': event.get('previous_codequality_scan_id'),
    }

    for key, value in event.items():
        if key.startswith('codequality_'):
            data[key] = value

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


def uses_isolated_codequality_lambda(event: Dict[str, Any]) -> bool:
    return ISOLATED_CODEQUALITY_FLAG in (event.get("featureflags") or [])


def invoke_isolated_codequality_lambda(data: Dict[str, Any], tenant_id: str) -> Tuple[bool, str]:
    """Invoke the tenant-isolated codequality lambda.

    boto3 1.39 does not model TenantId on Invoke, so the header is added before signing.
    PER_TENANT functions reject invokes that omit X-Amz-Tenant-Id.
    """
    client = boto3.client("lambda", region_name=AWS_REGION or "eu-west-1")

    def add_tenant_header(request, **_kwargs):
        request.headers["X-Amz-Tenant-Id"] = tenant_id

    client.meta.events.register("before-sign.lambda.Invoke", add_tenant_header)

    try:
        response = client.invoke(
            FunctionName=ISOLATED_CODEQUALITY_FUNCTION,
            InvocationType="Event",
            Payload=json.dumps(data).encode("utf-8"),
        )
    except (ClientError, NoCredentialsError, EndpointConnectionError) as error:
        error_msg = f"Failed to invoke isolated codequality lambda: {error}"
        LOG.error(error_msg)
        return False, error_msg

    status_code = response.get("StatusCode")
    if status_code != 202:
        error_msg = f"Isolated codequality invoke returned HTTP {status_code}"
        LOG.error(error_msg)
        return False, error_msg

    LOG.info("Invoked isolated codequality lambda for tenant %s", tenant_id)
    return True, "Triggered isolated codequality lambda."


def _invoke_local_codequality_lambda(payload: Dict[str, Any]) -> bytes:
    """
    Invoke the local codequality lambda container via the Lambda Runtime HTTP API.
    Used only in development mode (NODE_ENV=development).
    """
    if os.environ.get("APP_ENV") != 'development':
        raise Exception("APP_ENV is not development, cannot invoke local codequality lambda.")

    body = json.dumps(payload).encode("utf-8")
    request = Request(
        LOCAL_CODEQUALITY_INVOKE_URL,
        data=body,
        headers={"content-type": "application/json"},
        method="POST",
    )

    try:
        with urlopen(request, timeout=10) as resp:
            return resp.read()
    except HTTPError as e:
        raise Exception(f"Local codequality invoke failed with HTTP {e.code}")
    except URLError as e:
        raise Exception(f"Local codequality invoke failed: {e}")


async def push_message_to_sqs(event: Dict[str, Any]) -> Tuple[bool, str]:
    """
    Send a message to SQS queue for code quality analysis.

    In development (NODE_ENV=development):
      - invoke local lambda-code-quality container over HTTP (no AWS SQS dependency)

    In other envs:
      - when codequality_isolated_lambda is set, invoke codequality-isolated directly
      - otherwise send to the AWS SQS queue.

    Returns:
        Tuple[bool, str]: (success_status, message)
        - success_status: True if message sent successfully, False otherwise
        - message: Success message or error description

    Raises:
        ValueError: If required fields are missing or environment is invalid
        NotImplementedError: If the environment is not supported

    Note:
        The SQS message uses a specific field mapping from the event structure:
        - sys_group_id → event.get('sys_group_id')
        - aikido_repo_id → event.get('repo_id')
        - scan_id → event.get('scan_id')
        - Plus additional optional fields for code quality analysis
    """
    try:
        # Build message data from event
        data = build_message_data(event)

        # Validate required fields
        missing_fields = validate_required_fields(data)
        if missing_fields:
            error_msg = f"Missing required fields: {missing_fields}"
            LOG.error(f"Validation failed: {error_msg}")
            return False, error_msg

        # Get environment and queue URL
        environment = get_environment()
        queue_url = get_queue_url(environment)

        LOG.info(f"Environment: {environment.value}")
        APP_ENV = os.getenv('APP_ENV')
        LOG.info(f"APP_ENV: {APP_ENV}")

        if environment == Environment.DEVELOPMENT:
            LOG.info("Development mode: invoking local codequality lambda instead of SQS.")
            LOG.info(f"Local codequality invoke URL: {LOCAL_CODEQUALITY_INVOKE_URL}")
            LOG.debug(f"Message data: {json.dumps(data, default=str)}")

            response_bytes = _invoke_local_codequality_lambda(data)
            LOG.info(f"Local codequality lambda responded with {len(response_bytes)} bytes")
            return True, "Triggered local codequality lambda."

        if uses_isolated_codequality_lambda(event):
            LOG.info("codequality_isolated_lambda is enabled, invoking %s", ISOLATED_CODEQUALITY_FUNCTION)
            return invoke_isolated_codequality_lambda(data, str(data["sys_group_id"]))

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
