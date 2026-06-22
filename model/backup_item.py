from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class BackupItem:
    """Represents a single backup operation."""
    source: str
    destination: str
    version: int
    zipped: bool = False
    status: str = "pending"
    file_count: int = 0
    duration: float = 0.0
    timestamp: datetime = field(default_factory=datetime.now)

    def to_dict(self) -> dict:
        return {
            "source": self.source,
            "destination": self.destination,
            "version": self.version,
            "zipped": self.zipped,
            "status": self.status,
            "file_count": self.file_count,
            "duration": round(self.duration, 2),
            "timestamp": self.timestamp.isoformat(),
        }
