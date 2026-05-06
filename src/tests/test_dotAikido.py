import os

from zipfile import ZipFile
from dotAikido import get_excluded_paths_from_dot_aikido_file, get_excluded_paths_from_dot_aikido_yaml


def test_reads_path_exceptions_from_dot_aikido():
    # contains a file `src/.aikido`
    file_name = os.path.dirname(__file__) + "/assets/dot_aikido.zip"
    zip_file = ZipFile(open(file_name, "rb"))

    excluded_paths = get_excluded_paths_from_dot_aikido_file(zip_file)

    assert excluded_paths == ["path1", "path2/path3"]


def test_handles_invalid_yaml_from_dot_aikido():
    # contains a file `src/.aikido`
    file_name = os.path.dirname(__file__) + "/assets/dot_aikido_invalid.zip"
    zip_file = ZipFile(open(file_name, "rb"))

    excluded_paths = get_excluded_paths_from_dot_aikido_file(zip_file)

    assert excluded_paths == []


def test_exclude_paths_filters_yaml_null_and_non_strings():
    """YAML sequence entries can be null (~ / null / empty dash); those must not reach substring checks."""
    yaml_text = """
exclude:
  paths:
    - valid/
    - null
    - ~
    -
    - 42
"""
    assert get_excluded_paths_from_dot_aikido_yaml(yaml_text) == ["valid/"]
