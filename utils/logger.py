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
        mode = "ZIP" if item.zipped else "COPY"
        self._logger.info(
            f"BACKUP | status={item.status} | version=v{item.version} | "
            f"mode={mode} | files={item.file_count} | "
            f"duration={round(item.duration, 2)}s | "
            f"src={item.source} | dest={item.destination}"
        )

    def log_error(self, path: str, error: str) -> None:
        self._logger.error(f"ERROR | path={path} | {error}")

    def log_info(self, message: str) -> None:
        self._logger.info(f"INFO | {message}")
