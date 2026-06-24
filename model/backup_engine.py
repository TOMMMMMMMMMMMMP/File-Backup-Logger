import os
import shutil
import time
from pathlib import Path
from model.backup_item import BackupItem
from utils.logger import AppLogger
from backup import generate_backup_name, count_files, is_empty, zip_folder


class BackupEngine:
    """Core backup logic: copy, zip, versioning."""

    def __init__(self):
        self.logger = AppLogger()
        self.history: list[BackupItem] = []

    def backup(self, source: str, dest_parent: str, zipped: bool = False) -> BackupItem:
        """Run a full backup of source into dest_parent."""
        self._validate(source, dest_parent)

        dest_path = generate_backup_name(dest_parent, zipped)
        version = len([d for d in os.listdir(dest_parent) if d.startswith("backup_")])

        item = BackupItem(
            source=source,
            destination=dest_path,
            version=version,
            zipped=zipped,
        )

        start = time.time()
        try:
            if zipped:
                zip_folder(source, dest_path)
            else:
                shutil.copytree(source, dest_path)

            item.file_count = count_files(source)
            item.duration = time.time() - start
            item.status = "success"
            self.logger.log_backup(item)

        except PermissionError as e:
            item.status = "error"
            item.duration = time.time() - start
            self.logger.log_error(source, f"Permission denied: {e}")
            raise PermissionError(f"Permission denied: {e}")
        except Exception as e:
            item.status = "error"
            item.duration = time.time() - start
            self.logger.log_error(source, str(e))
            raise

        self.history.append(item)
        return item

    def _validate(self, source: str, dest_parent: str) -> None:
        """Validate source and destination before backup."""
        if not os.path.exists(source):
            raise FileNotFoundError(f"Source folder not found: {source}")
        if not os.path.isdir(source):
            raise NotADirectoryError(f"Source is not a directory: {source}")
        if not os.path.exists(dest_parent):
            raise FileNotFoundError(f"Destination folder not found: {dest_parent}")
        if not os.access(dest_parent, os.W_OK):
            raise PermissionError(f"No write permission on destination: {dest_parent}")
        if is_empty(source):
            raise ValueError(f"Source folder is empty: {source}")
