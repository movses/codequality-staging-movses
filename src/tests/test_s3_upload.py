import pytest
from unittest.mock import patch, MagicMock
import os
import tempfile

import uploadToS3
from uploadToS3 import encrypt_and_upload_to_s3


@patch('uploadToS3.kms_client')
@patch('uploadToS3.s3_client')
def test_s3_upload_kms_failure(mock_s3_client, mock_kms_client):
    """Test KMS failure handling"""
    # Mock KMS failure
    mock_kms_client.generate_data_key.side_effect = Exception("KMS credentials not found")
    
    # Create a temporary file for testing
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(b"test content")
        temp_file_path = temp_file.name
    
    try:
        # Test that the function raises an exception
        with pytest.raises(Exception, match="KMS credentials not found"):
            encrypt_and_upload_to_s3(temp_file_path)
        
        # Verify S3 was not called
        mock_s3_client.put_object.assert_not_called()
        
    finally:
        # Clean up
        os.unlink(temp_file_path)


def test_s3_upload_aws_clients_not_initialized():
    """Test behavior when AWS clients are not initialized"""
    # Temporarily set clients to None
    original_kms_client = uploadToS3.kms_client
    original_s3_client = uploadToS3.s3_client
    
    try:
        uploadToS3.kms_client = None
        uploadToS3.s3_client = None
        
        # Create a temporary file for testing
        with tempfile.NamedTemporaryFile(delete=False) as temp_file:
            temp_file.write(b"test content")
            temp_file_path = temp_file.name
        
        try:
            # Test that the function raises an exception
            with pytest.raises(Exception, match="AWS clients not initialized"):
                encrypt_and_upload_to_s3(temp_file_path)
        finally:
            # Clean up
            os.unlink(temp_file_path)
            
    finally:
        # Restore original clients
        uploadToS3.kms_client = original_kms_client
        uploadToS3.s3_client = original_s3_client


@patch('uploadToS3.kms_client')
@patch('uploadToS3.s3_client')
def test_s3_upload_s3_failure(mock_s3_client, mock_kms_client):
    """Test S3 upload failure handling"""
    # Mock KMS response with proper 32-byte key
    mock_kms_client.generate_data_key.return_value = {
        "Plaintext": b"12345678901234567890123456789012",  # Exactly 32 bytes
        "CiphertextBlob": b"encrypted_key"
    }
    
    # Mock S3 failure
    mock_s3_client.put_object.side_effect = Exception("S3 upload failed")
    
    # Create a temporary file for testing
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(b"test content")
        temp_file_path = temp_file.name
    
    try:
        # Test that the function raises an exception
        with pytest.raises(Exception, match="S3 upload failed"):
            encrypt_and_upload_to_s3(temp_file_path)
        
        # Verify KMS was called
        mock_kms_client.generate_data_key.assert_called_once()
        
    finally:
        # Clean up
        os.unlink(temp_file_path)


@patch('uploadToS3.kms_client')
@patch('uploadToS3.s3_client')
def test_s3_upload_success(mock_s3_client, mock_kms_client):
    """Test successful S3 upload"""
    # Mock KMS response with proper 32-byte key
    mock_kms_client.generate_data_key.return_value = {
        "Plaintext": b"12345678901234567890123456789012",  # Exactly 32 bytes
        "CiphertextBlob": b"encrypted_key"
    }
    
    # Mock S3 response
    mock_s3_client.put_object.return_value = {"ResponseMetadata": {"HTTPStatusCode": 200}}
    
    # Create a temporary file for testing
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(b"test content")
        temp_file_path = temp_file.name
    
    try:
        # Test the function
        encrypt_and_upload_to_s3(temp_file_path)
        
        # Verify KMS was called
        mock_kms_client.generate_data_key.assert_called_once()
        
        # Verify S3 was called
        mock_s3_client.put_object.assert_called_once()
        
    finally:
        # Clean up
        os.unlink(temp_file_path)
