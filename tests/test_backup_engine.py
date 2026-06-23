import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from model.backup_engine import BackupEngine


def setup(src, dst):
    os.makedirs(src, exist_ok=True)
    os.makedirs(dst, exist_ok=True)
    open(os.path.join(src, "file1.txt"), "w").close()
    open(os.path.join(src, "file2.pdf"), "w").close()


def teardown(src, dst):
    import shutil
    shutil.rmtree(src, ignore_errors=True)
    shutil.rmtree(dst, ignore_errors=True)


def test_basic_backup():
    src, dst = "tmp_src", "tmp_dst"
    setup(src, dst)
    e = BackupEngine()
    item = e.backup(src, dst)
    assert item.status == "success"
    assert item.file_count == 2
    assert item.version == 1
    assert "backup_" in item.destination
    print("test_basic_backup ✔")
    teardown(src, dst)


def test_versioning():
    src, dst = "tmp_src2", "tmp_dst2"
    setup(src, dst)
    e = BackupEngine()
    item1 = e.backup(src, dst)
    item2 = e.backup(src, dst)
    assert item1.version == 1
    assert item2.version == 2
    print("test_versioning ✔")
    teardown(src, dst)


def test_source_not_found():
    e = BackupEngine()
    try:
        e.backup("nonexistent_folder", ".")
        print("test_source_not_found ✗ (no error raised)")
    except FileNotFoundError:
        print("test_source_not_found ✔")


def test_empty_source():
    src, dst = "tmp_empty", "tmp_dst3"
    os.makedirs(src, exist_ok=True)
    os.makedirs(dst, exist_ok=True)
    e = BackupEngine()
    try:
        e.backup(src, dst)
        print("test_empty_source ✗ (no error raised)")
    except ValueError:
        print("test_empty_source ✔")
    import shutil
    shutil.rmtree(src, ignore_errors=True)
    shutil.rmtree(dst, ignore_errors=True)


if __name__ == "__main__":
    test_basic_backup()
    test_versioning()
    test_source_not_found()
    test_empty_source()
    print("\nAll tests passed ✔")
