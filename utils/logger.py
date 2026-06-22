import logging
import os

LOG_DIR = os.path.join(os.path.dirname(__file__), "..", "logs")
os.makedirs(LOG_DIR, exist_ok=True)
LOG_FILE = os.path.join(LOG_DIR, "backup.log")


class AppLogger:
    """Handles all backup operation logging."""

    def __init__(self):
        logging.basicConfig(
            filename=LOG_FILE,
            level=logging.INFO,
            format="%(asctime)s | %(levelname)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        self._logger = logging.getLogger("BackupLogger")

    def log_backup(self, item) -> None:
        self._logger.info(
            f"BACKUP | {item.source} → {item.destination} | "
            f"v{item.version} | {item.file_count} files | "
            f"{round(item.duration, 2)}s | {'ZIP' if item.zipped else 'COPY'} | {item.status}"
        )

    def log_error(self, path: str, error: str) -> None:
        self._logger.error(f"ERROR | {path} | {error}")
