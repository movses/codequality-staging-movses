"""Common utility functions for the evaluation system."""

from pathlib import Path


def validate_directory(datasets_dir):
    """Validate directory path for security."""
    if ".." in datasets_dir or "~" in datasets_dir:
        return None

    datasets_path = Path(datasets_dir)
    if not datasets_path.exists():
        return None

    return datasets_path


def validate_file_path(file_path):
    """Security check: prevent path traversal."""
    return "../" not in str(file_path) and "..\\" not in str(file_path)


def safe_filename(text):
    """Convert text to a safe filename."""
    return text.lower().replace(" ", "-").replace("/", "-")
