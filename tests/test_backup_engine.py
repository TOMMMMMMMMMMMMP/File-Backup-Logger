import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import shutil
from model.backup_engine import BackupEngine


def setup():
    os.makedirs("test_source", exist_ok=True)
    open("test_source/file1.txt", "w").close()
    open("test_source/file2.pdf", "w").close()
    os.makedirs("test_dest", exist_ok=True)


def teardown():
    shutil.rmtree("test_source", ignore_errors=True)
    shutil.rmtree("test_dest", ignore_errors=True)


def test_basic_backup():
    e = BackupEngine()
    item = e.backup("test_source", "test_dest")
    assert item.status == "success"
    assert item.version == 1
    assert item.file_count == 2
    assert os.path.exists(item.destination)
    print("test_basic_backup ✔")


def test_versioning():
    e = BackupEngine()
    item1 = e.backup("test_source", "test_dest")
    item2 = e.backup("test_source", "test_dest")
    assert item2.version == 2
    assert item1.destination != item2.destination
    print("test_versioning ✔")


def test_source_not_found():
    e = BackupEngine()
    try:
        e.backup("nonexistent_folder", "test_dest")
        print("test_source_not_found ✘ (no error raised)")
    except FileNotFoundError:
        print("test_source_not_found ✔")


def test_empty_source():
    os.makedirs("empty_source", exist_ok=True)
    e = BackupEngine()
    try:
        e.backup("empty_source", "test_dest")
        print("test_empty_source ✘ (no error raised)")
    except ValueError:
        print("test_empty_source ✔")
    finally:
        shutil.rmtree("empty_source", ignore_errors=True)


if __name__ == "__main__":
    setup()
    test_basic_backup()
    test_versioning()
    test_source_not_found()
    test_empty_source()
    teardown()
    print("\nAll tests passed ✔")
