import os

from scm import ZipFolder

TEST_ROOT = os.path.dirname(__file__)


def test_zip_folder_pathes():
    file_name = TEST_ROOT + "/assets/sample.zip"
    pathes = ZipFolder(open(file_name, "rb")).file_pathes()

    assert str(pathes[0]) == "empty.txt"


def test_zip_folder_root():
    # one file inside folder
    file_name = TEST_ROOT + "/assets/sample.zip"
    assert ZipFolder(open(file_name, "rb")).find_root() == "sample"


def test_zip_folder_one_root():
    # one file on top level
    file_name = TEST_ROOT + "/assets/readme.zip"
    assert ZipFolder(open(file_name, "rb")).find_root() == ""
