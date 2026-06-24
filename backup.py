"""
backup.py — reusable helper functions for the backup engine.
These are pure functions with no side effects, easy to test independently.
"""
import os
import zipfile
from datetime import datetime
from pathlib import Path


def generate_backup_name(dest_parent: str, zipped: bool = False) -> str:
    """Generate a unique versioned backup folder/zip name."""
    timestamp_str = datetime.now().strftime("%Y-%m-%d")
    existing = [
        d for d in os.listdir(dest_parent)
        if d.startswith("backup_")
    ]
    version = len(existing) + 1
    name = f"backup_{timestamp_str}_v{version}"
    if zipped:
        name += ".zip"
    return os.path.join(dest_parent, name)


def count_files(folder: str) -> int:
    """Count all files in a folder recursively."""
    return sum(1 for _ in Path(folder).rglob("*") if _.is_file())


def is_empty(folder: str) -> bool:
    """Return True if folder contains no files."""
    return count_files(folder) == 0


def zip_folder(source: str, dest_zip: str) -> None:
    """Compress source folder into a ZIP file at dest_zip."""
    with zipfile.ZipFile(dest_zip, "w", zipfile.ZIP_DEFLATED) as zf:
        for file in Path(source).rglob("*"):
            if file.is_file():
                zf.write(file, file.relative_to(source))


def format_duration(seconds: float) -> str:
    """Return a human-readable duration string."""
    if seconds < 1:
        return f"{round(seconds * 1000)}ms"
    return f"{round(seconds, 2)}s"
