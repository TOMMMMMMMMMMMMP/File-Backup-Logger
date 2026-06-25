import json
import os
from model.backup_engine import BackupEngine
from model.backup_item import BackupItem

CONFIG_FILE = "config.json"


class AppController:
    """Bridges the View and the Model."""

    def __init__(self):
        self.engine = BackupEngine()
        self.config = self._load_config()

    def _load_config(self) -> dict:
        """Load config from JSON file."""
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, "r") as f:
                    return json.load(f)
            except Exception:
                pass
        return {"source": "", "destination": "", "zipped": False}

    def _save_config(self) -> None:
        """Save current config to JSON file."""
        try:
            with open(CONFIG_FILE, "w") as f:
                json.dump(self.config, f, indent=4)
        except Exception:
            pass

    def set_source(self, path: str) -> None:
        self.config["source"] = path
        self._save_config()

    def set_destination(self, path: str) -> None:
        self.config["destination"] = path
        self._save_config()

    def set_zipped(self, zipped: bool) -> None:
        self.config["zipped"] = zipped
        self._save_config()

    def get_source(self) -> str:
        return self.config.get("source", "")

    def get_destination(self) -> str:
        return self.config.get("destination", "")

    def get_zipped(self) -> bool:
        return self.config.get("zipped", False)

    def run_backup(self) -> tuple[BackupItem | None, str | None]:
        """
        Run the backup operation.
        Returns (item, None) on success or (None, error_message) on failure.
        """
        source = self.get_source()
        destination = self.get_destination()

        if not source:
            return None, "No source folder selected."
        if not destination:
            return None, "No destination folder selected."

        try:
            item = self.engine.backup(source, destination, self.get_zipped())
            return item, None
        except FileNotFoundError as e:
            return None, str(e)
        except PermissionError as e:
            return None, str(e)
        except ValueError as e:
            return None, str(e)
        except Exception as e:
            return None, f"Unexpected error: {e}"
