import os
import tempfile

from scm import ZipFolder, non_binary_or_big, is_minified, is_skippable_directory, is_auto_generated
from zipfile import ZipInfo

TEST_ROOT = os.path.dirname(__file__)


def test_zip_folder_pathes():
    file_name = TEST_ROOT + "/assets/sample.zip"
    pathes = ZipFolder(open(file_name, "rb")).file_pathes()

    assert str(pathes[0]) == "empty.txt"


def test_zip_folder_chars_in_path():
    file_name = TEST_ROOT + "/assets/folder_with_space.zip"
    pathes = ZipFolder(open(file_name, "rb")).file_pathes()

    assert str(pathes[0]) == "inside folder/@at.in.filename"


def test_non_binary_or_big():
    # folders should be extracted
    assert non_binary_or_big(ZipInfo(filename="folder/")) is True

    # files with blacklist extension
    assert non_binary_or_big(ZipInfo(filename="system.dll")) is False

    # big files from blacklist
    zip_info = ZipInfo(filename="big.txt")
    zip_info.file_size = 10_000_000
    assert non_binary_or_big(zip_info) is False

    # some usual file
    assert non_binary_or_big(ZipInfo(filename="code.js")) is True

    # Tests.cs contains blacklist, should be case sensitivity:
    assert non_binary_or_big(ZipInfo(filename="AuctionRepositoryTests.cs")) is False
    assert non_binary_or_big(ZipInfo(filename="contests.cs")) is True

    assert non_binary_or_big(ZipInfo(filename="proxy_test.go")) is False
    assert non_binary_or_big(ZipInfo(filename="attest.go")) is True


def test_non_binary_or_big_edge():
    # big php is ok
    zip_info = ZipInfo(filename="big.php")
    zip_info.file_size = 500_000
    assert non_binary_or_big(zip_info) is True

    # big js is not ok
    zip_info = ZipInfo(filename="big.js")
    zip_info.file_size = 500_000
    assert non_binary_or_big(zip_info) is False


def test_rename_on_extract():
    file_name = TEST_ROOT + "/assets/plist_in_src_folder.zip"
    zip_folder = ZipFolder(open(file_name, "rb"))
    pathes = zip_folder.file_pathes()

    assert str(pathes[0]) == "main.java"
    assert str(pathes[1]) == "src/main.plist"

    temp_folder = tempfile.mkdtemp()
    zip_folder.extract_all_to(temp_folder, [], [])

    # check if plist file is renamed to plist.xml
    assert not os.path.isfile(temp_folder + "/src/main.plist")
    assert os.path.isfile(temp_folder + "/src/main.plist.xml")


def test_is_minified_true():
    # 12582 bytes / 28 lines ~ 449 bytes per line
    f = open(TEST_ROOT + "/assets/lodash.core.min.js", "rb")
    lodash_min = f.read()
    assert is_minified(lodash_min) is True

    # 87k bytes / 2 lines ~ 40k bytes per line
    f = open(TEST_ROOT + "/assets/jquery-3.7.1.min.js", "rb")
    jquery_min = f.read()
    assert is_minified(jquery_min) is True

    # 100kbytes / 5 lines ~ 20k bytes per line
    f = open(TEST_ROOT + "/assets/mootools-core.min.js", "rb")
    mootools_min = f.read()
    assert is_minified(mootools_min) is True

    # 16Kb / 8 lines ~ 2k bytes per line
    f = open(TEST_ROOT + "/assets/prism.js", "rb")
    prism_min = f.read()
    assert is_minified(prism_min) is True


def test_is_minified_false():
    # 14032 / 448 lines ~ 31 bytes per line
    f = open(TEST_ROOT + "/assets/sqllite.os.c", "rb")
    sqllite_min = f.read()
    assert is_minified(sqllite_min) is False

    # random java file from github that looks pretty dense
    f = open(TEST_ROOT + "/assets/Makefile.java", "rb")
    mkfilejava = f.read()
    assert is_minified(mkfilejava) is False

    sample_code = b"""
        ususal = True
    """
    assert is_minified(sample_code) is False


def test_is_skippable_directory_true():
    assert is_skippable_directory("blib/node_modules/blob", ["node_modules"]) is True
    assert is_skippable_directory("node_modules", ["node_modules", "vendor"]) is True
    assert is_skippable_directory("/vendor/sflkdsdf/", ["node_modules", "vendor"]) is True
    assert is_skippable_directory("jlsdfjvendorsdlkfjlsd", ["vendor"]) is True
    assert is_skippable_directory("vendor", []) is False
    assert is_skippable_directory("vendor", ["node_modules"]) is False


def test_is_auto_generated():
    f = open(TEST_ROOT + "/assets/Settings.Designer.cs", "rb")
    auto_generated_file = f.read()
    assert is_auto_generated(auto_generated_file) is True
    f = open(TEST_ROOT + "/assets/IContactAgent.cs", "rb")
    auto_generated_file2 = f.read()
    assert is_auto_generated(auto_generated_file2) is True
    f = open(TEST_ROOT + "/assets/sqllite.os.c", "rb")
    non_auto_generated_file = f.read()
    assert is_auto_generated(non_auto_generated_file) is False
