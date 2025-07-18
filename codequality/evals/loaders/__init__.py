"""Dataset loaders for connecting to external data sources."""

from .base import DatasetLoader, TestCase
from .cli_loader import CLIDatasetLoader
from .local_loader import LocalDatasetLoader

__all__ = ['DatasetLoader', 'TestCase', 'CLIDatasetLoader', 'LocalDatasetLoader'] 