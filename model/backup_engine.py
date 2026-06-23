import os
import shutil
import time
import zipfile
from datetime import datetime
from pathlib import Path
from model.backup_item import BackupItem
from utils.logger import AppLogger


class BackupEngine:
    """Core backup logic: copy, zip, versioning."""

    def __init__(self):
        self.logger = AppLogger()
        self.history: list[BackupItem] = []

    def backup(self, source: str, dest_parent: str, zipped: bool = False) -> BackupItem:
        """Run a full backup of source into dest_parent."""

        # ── Error handling ──────────────────────────────────────────
        if not source or not dest_parent:
            raise ValueError("Source and destination folders must be specified.")
        if not os.path.exists(source):
            raise FileNotFoundError(f"Source folder not found: {source}")
        if not os.path.isdir(source):
            raise NotADirectoryError(f"Source is not a directory: {source}")
        if not os.path.exists(dest_parent):
            raise FileNotFoundError(f"Destination folder not found: {dest_parent}")
        if os.path.abspath(source) == os.path.abspath(dest_parent):
            raise ValueError("Source and destination cannot be the same folder.")

        files_in_source = list(Path(source).rglob("*"))
        if not any(f.is_file() for f in files_in_source):
            raise ValueError("Source folder is empty — nothing to backup.")

        # ── Build destination name with timestamp + version ─────────
        version = self._next_version(dest_parent)
        timestamp_str = datetime.now().strftime("%Y-%m-%d")
        folder_name = f"backup_{timestamp_str}_v{version}"
        dest_path = os.path.join(dest_parent, folder_name)

        item = BackupItem(
            source=source,
            destination=dest_path,
            version=version,
            zipped=zipped,
        )

        # ── Run the backup ──────────────────────────────────────────
        start = time.time()
        try:
            if zipped:
                self._copy_zipped(source, dest_path)
            else:
                shutil.copytree(source, dest_path)

            item.file_count = self._count_files(source)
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

    def _next_version(self, dest_parent: str) -> int:
        """Find the next available version number based on existing backups."""
        existing = [
            d for d in os.listdir(dest_parent)
            if d.startswith("backup_") and os.path.isdir(os.path.join(dest_parent, d))
        ]
        return len(existing) + 1

    def _copy_zipped(self, source: str, dest_path: str) -> None:
        """Copy source folder as a ZIP file."""
        zip_path = dest_path + ".zip"
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
            for file in Path(source).rglob("*"):
                if file.is_file():
                    zf.write(file, file.relative_to(source))

    def _count_files(self, folder: str) -> int:
        """Count all files in a folder recursively."""
        return sum(1 for _ in Path(folder).rglob("*") if _.is_file())
