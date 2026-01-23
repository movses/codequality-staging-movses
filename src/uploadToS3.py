import boto3
import json
import struct
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from logger import logger as LOG

# Get KMS key and region from environment variables with fallbacks
S3_KMS_KEY_ID = os.getenv("S3_KMS_KEY_ID")
REGION = os.getenv("AWS_REGION")
APP_ENV = os.getenv("APP_ENV")
if APP_ENV is None:
    raise Exception("APP_ENV must be set (no default)")

# Initialize AWS clients with error handling
try:
    kms_client = boto3.client("kms", region_name=REGION)
    s3_client = boto3.client("s3", region_name=REGION)
    LOG.info("AWS clients initialized successfully")
except Exception as e:
    LOG.warning(f"Failed to initialize AWS clients: {str(e)}")
    kms_client = None
    s3_client = None


def validate_aws_clients():
    """Validate that AWS clients are properly initialized."""
    if s3_client is None:
        raise Exception("S3 client not initialized. Check AWS credentials and permissions.")

    # In development we use SSE-S3 (bucket default) and skip KMS entirely
    if APP_ENV != "development" and kms_client is None:
        raise Exception("KMS client not initialized. Check AWS credentials and permissions.")


def generate_kms_data_key():
    """Generate a data key from KMS."""
    try:
        resp = kms_client.generate_data_key(KeyId=S3_KMS_KEY_ID, KeySpec="AES_256")
        plaintext_key = resp["Plaintext"]
        encrypted_data_key = resp["CiphertextBlob"]
        LOG.info("Successfully generated KMS data key")
        return plaintext_key, encrypted_data_key
    except Exception as e:
        LOG.error(f"Failed to generate KMS data key: {e}")
        raise e


def encrypt_data(data, plaintext_key):
    """Encrypt data using AES-256-GCM."""
    iv = os.urandom(12)
    aesgcm = AESGCM(plaintext_key)
    ciphertext = aesgcm.encrypt(iv, data, None)  # ciphertext + tag
    return iv, ciphertext


def create_encrypted_payload(encrypted_data_key, iv, ciphertext):
    """Create the final encrypted payload with header."""
    header = {
        "algorithm": "AES-256-GCM",
        "encryptedDataKey": encrypted_data_key.hex(),
        "iv": iv.hex(),
    }
    header_bytes = json.dumps(header).encode("utf-8")
    header_len = struct.pack(">I", len(header_bytes))  # 4 bytes big-endian

    # Concatenate: [len][header][ciphertext]
    return header_len + header_bytes + ciphertext


def upload_to_s3(bucket, key, payload):
    """Upload encrypted payload to S3."""
    try:
        s3_client.put_object(
            Bucket=bucket, Key=key, Body=payload, ContentType="application/octet-stream"
        )
        LOG.info(f"✅ Uploaded {key} to {bucket} (client-side KMS encrypted)")
    except Exception as e:
        LOG.error(f"Failed to upload to S3: {str(e)}")
        raise


def encrypt_and_upload_to_s3(zip_data, bucket, key=None):
    """Main function to encrypt and upload data to S3."""
    # Validate AWS clients
    validate_aws_clients()

    LOG.info(f"Starting S3 upload process to {bucket} (APP_ENV={APP_ENV})")

    if APP_ENV == "development":
        # Local-dev bucket uses SSE-S3 (bucket default). No KMS calls here.
        try:
            s3_client.put_object(
                Bucket=bucket,
                Key=key,
                Body=zip_data,
                ContentType="application/octet-stream",
                ServerSideEncryption="AES256",
            )
            LOG.info(f"✅ Uploaded {key} to {bucket} (server-side SSE-S3)")
            return
        except Exception as e:
            LOG.error(f"Failed to upload to S3 (development mode): {str(e)}")
            raise

    # Generate KMS data key (non-development only)
    plaintext_key, encrypted_data_key = generate_kms_data_key()

    try:
        # Encrypt data
        iv, ciphertext = encrypt_data(zip_data, plaintext_key)

        # Create encrypted payload
        payload = create_encrypted_payload(encrypted_data_key, iv, ciphertext)

        # Upload to S3
        upload_to_s3(bucket, key, payload)
    finally:
        # Zero plaintext key for security
        del plaintext_key
