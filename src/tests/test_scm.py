import os

from scm import ZipFolder

TEST_ROOT = os.path.dirname(__file__)


def test_zip_folder_pathes():
    file_name = TEST_ROOT + "/assets/sample.zip"
    pathes = ZipFolder(open(file_name, "rb")).file_pathes()

    assert str(pathes[0]) == "empty.txt"
