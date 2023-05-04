import os

from scm import ZipFolder, non_binary_or_big
from zipfile import ZipInfo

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

def test_zip_folder_chars_in_path():
    file_name = TEST_ROOT + "/assets/folder_with_space.zip"
    pathes = ZipFolder(open(file_name, "rb")).file_pathes()

    assert str(pathes[0]) == "inside folder/@at.in.filename"


def test_non_binary_or_big():
    # folders should be extracted
    assert non_binary_or_big(ZipInfo(filename="folder/")) == True

    # files with blacklist extension
    assert non_binary_or_big(ZipInfo(filename="system.dll")) == False

    # big files from blacklist
    zip_info = ZipInfo(filename="big.txt")
    zip_info.file_size = 10_000_000
    assert non_binary_or_big(zip_info) == False

    # some usual file
    assert non_binary_or_big(ZipInfo(filename="code.js")) == True

