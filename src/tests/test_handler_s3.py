import pytest
from unittest.mock import patch, MagicMock
import tempfile
import os

from handler import start_scanns
from scm import ZipFolder


@patch('handler.run_aikido_sast')
@patch('handler.encrypt_and_upload_to_s3')
@patch('handler.get_scm_repo')
def test_start_scanns_s3_upload_success(mock_get_scm_repo, mock_encrypt_upload, mock_run_aikido):
    """Test successful S3 upload in start_scanns"""
    # Mock the zip folder
    mock_zip_folder = MagicMock()
    mock_zip_folder.extract_all_to.return_value = None
    mock_zip_folder.find_root.return_value = "test-repo"
    mock_zip_folder.file_pathes.return_value = ["file1.py", "file2.py"]
    mock_get_scm_repo.return_value = mock_zip_folder
    
    # Mock successful S3 upload
    mock_encrypt_upload.return_value = None
    
    # Mock the scanner to avoid running actual subprocesses
    mock_run_aikido.return_value = None
    
    # Test the function
    event = {
        "scm_type": "github",
        "scanners": ["aikido"],
        "sys_group_id": 1
    }
    
    start_scanns(event)
    
    # Verify S3 upload was called
    mock_encrypt_upload.assert_called_once()


@patch('handler.run_aikido_sast')
@patch('handler.encrypt_and_upload_to_s3')
@patch('handler.get_scm_repo')
def test_start_scanns_s3_upload_failure_continues(mock_get_scm_repo, mock_encrypt_upload, mock_run_aikido):
    """Test that S3 upload failure doesn't stop the scan"""
    # Mock the zip folder
    mock_zip_folder = MagicMock()
    mock_zip_folder.extract_all_to.return_value = None
    mock_zip_folder.find_root.return_value = "test-repo"
    mock_zip_folder.file_pathes.return_value = ["file1.py", "file2.py"]
    mock_get_scm_repo.return_value = mock_zip_folder
    
    # Mock S3 upload failure
    mock_encrypt_upload.side_effect = Exception("S3 upload failed")
    
    # Mock the scanner to avoid running actual subprocesses
    mock_run_aikido.return_value = None
    
    # Test the function - should not raise an exception
    event = {
        "scm_type": "github",
        "scanners": ["aikido"],
        "sys_group_id": 1
    }
    
    # This should not raise an exception
    start_scanns(event)
    
    # Verify S3 upload was attempted
    mock_encrypt_upload.assert_called_once()
    
    # Verify the scanner still ran
    mock_run_aikido.assert_called_once()


@patch('handler.run_aikido_sast')
@patch('handler.ENABLE_S3_UPLOAD', False)
@patch('handler.encrypt_and_upload_to_s3')
@patch('handler.get_scm_repo')
def test_start_scanns_s3_upload_disabled(mock_get_scm_repo, mock_encrypt_upload, mock_run_aikido):
    """Test that S3 upload is skipped when disabled"""
    # Mock the zip folder
    mock_zip_folder = MagicMock()
    mock_zip_folder.extract_all_to.return_value = None
    mock_zip_folder.find_root.return_value = "test-repo"
    mock_zip_folder.file_pathes.return_value = ["file1.py", "file2.py"]
    mock_get_scm_repo.return_value = mock_zip_folder
    
    # Mock the scanner to avoid running actual subprocesses
    mock_run_aikido.return_value = None
    
    # Test the function
    event = {
        "scm_type": "github",
        "scanners": ["aikido"],
        "sys_group_id": 1
    }
    
    start_scanns(event)
    
    # Verify S3 upload was not called
    mock_encrypt_upload.assert_not_called()
    
    # Verify the scanner still ran
    mock_run_aikido.assert_called_once()


@patch('handler.run_aikido_sast')
@patch('handler.ENABLE_S3_UPLOAD', True)
@patch('handler.encrypt_and_upload_to_s3')
@patch('handler.get_scm_repo')
def test_start_scanns_s3_upload_enabled(mock_get_scm_repo, mock_encrypt_upload, mock_run_aikido):
    """Test that S3 upload is called when enabled"""
    # Mock the zip folder
    mock_zip_folder = MagicMock()
    mock_zip_folder.extract_all_to.return_value = None
    mock_zip_folder.find_root.return_value = "test-repo"
    mock_zip_folder.file_pathes.return_value = ["file1.py", "file2.py"]
    mock_get_scm_repo.return_value = mock_zip_folder
    
    # Mock successful S3 upload
    mock_encrypt_upload.return_value = None
    
    # Mock the scanner to avoid running actual subprocesses
    mock_run_aikido.return_value = None
    
    # Test the function
    event = {
        "scm_type": "github",
        "scanners": ["aikido"],
        "sys_group_id": 1
    }
    
    start_scanns(event)
    
    # Verify S3 upload was called
    mock_encrypt_upload.assert_called_once()
    
    # Verify the scanner still ran
    mock_run_aikido.assert_called_once()
