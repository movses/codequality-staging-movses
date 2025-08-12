import boto3
import json
import struct
import uuid
import zipfile
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import logging as LOG
import io

# Get KMS key and region from environment variables with fallbacks
KMS_KEY_ID = os.getenv("KMS_KEY_ID")
REGION = os.getenv("AWS_REGION")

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
    if kms_client is None or s3_client is None:
        raise Exception(
            "AWS clients not initialized. Check AWS credentials and permissions."
        )


def generate_s3_key(key=None):
    """Generate a unique S3 key if not provided."""
    if key is None:
        unique_id = str(uuid.uuid4())
        key = f"scm-repo-{unique_id}.zip.enc"
    return key


def generate_kms_data_key():
    """Generate a data key from KMS."""
    try:
        resp = kms_client.generate_data_key(KeyId=KMS_KEY_ID, KeySpec="AES_256")
        plaintext_key = resp["Plaintext"]
        encrypted_data_key = resp["CiphertextBlob"]
        LOG.info("Successfully generated KMS data key")
        return plaintext_key, encrypted_data_key
    except Exception as e:
        LOG.error(f"Failed to generate KMS data key: {e}")
        raise e


def read_zip_data(zip_folder):
    """Read zip data from either a ZipFolder object or file path."""
    if hasattr(zip_folder, "zip_file"):
        # This is a ZipFolder object, recreate the zip data from the ZipFile
        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as new_zip:
            for file_info in zip_folder.zip_file.infolist():
                file_data = zip_folder.zip_file.read(file_info.filename)
                new_zip.writestr(file_info.filename, file_data)
        zip_buffer.seek(0)
        return zip_buffer.read()
    else:
        if "../" in zip_folder or "..\\" in zip_folder:
            raise Exception("Invalid file path")

        # This is a file path, read the file
        with open(zip_folder, "rb") as f:
            return f.read()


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


def encrypt_and_upload_to_s3(zip_folder, bucket, key=None):
    """Main function to encrypt and upload data to S3."""
    # Validate AWS clients
    validate_aws_clients()

    # Generate S3 key if not provided
    generated_key = generate_s3_key(key)

    LOG.info(f"Starting S3 upload process for {zip_folder} to {bucket}/{generated_key}")

    # Generate KMS data key
    plaintext_key, encrypted_data_key = generate_kms_data_key()

    try:
        # Read zip data
        data = read_zip_data(zip_folder)

        # Encrypt data
        iv, ciphertext = encrypt_data(data, plaintext_key)

        # Create encrypted payload
        payload = create_encrypted_payload(encrypted_data_key, iv, ciphertext)

        # Upload to S3
        upload_to_s3(bucket, generated_key, payload)

    finally:
        # Zero plaintext key for security
        del plaintext_key
