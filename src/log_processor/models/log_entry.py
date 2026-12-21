
from datetime import datetime


class LogEntry:
    """Represents a single log entry."""

    VALID_LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}

    def __init__(self, timestamp: datetime, level: str, message: str):
        if not isinstance(timestamp, datetime):
            raise TypeError("Timestamp must be a datetime object")

        if not isinstance(level, str) or level not in self.VALID_LEVELS:
            raise ValueError("Invalid log level")

        if not isinstance(message, str) or not message.strip():
            raise ValueError("Message must be a non-empty string")

        self._timestamp = timestamp
        self._level = level
        self._message = message.strip()

    @classmethod
    def from_line(cls, line: str):
        """Creates a LogEntry from a log line."""
        if not isinstance(line, str):
            raise TypeError("Log line must be a string")

        parts = line.strip().split(maxsplit=2)

        if len(parts) != 3:
            raise ValueError("Invalid log entry format")

        timestamp = datetime.strptime(
            f"{parts[0]} {parts[1]}",
            "%Y-%m-%d %H:%M:%S"
        )

        log_data = parts[2].split(maxsplit=1)

        if len(log_data) != 2:
            raise ValueError("Log level or message is missing")

        level, message = log_data

        return cls(timestamp, level, message)

    @classmethod
    def from_dict(cls, data: dict):
        """Creates a LogEntry from a dictionary."""
        if not isinstance(data, dict):
            raise TypeError("Data must be a dictionary")

        return cls(
            timestamp=datetime.fromisoformat(data["timestamp"])
            if isinstance(data["timestamp"], str)
            else data["timestamp"],
            level=data["level"],
            message=data["message"]
        )

    @property
    def timestamp(self):
        return self._timestamp

    @property
    def level(self):
        return self._level

    @property
    def message(self):
        return self._message

    def __str__(self):
        return (
            f"{self._timestamp:%Y-%m-%d %H:%M:%S} "
            f"{self._level} {self._message}"
        )

    def __repr__(self):
        return (
            f"LogEntry(timestamp={self._timestamp!r}, "
            f"level={self._level!r}, message={self._message!r})"
        )

    def __eq__(self, other):
        if not isinstance(other, LogEntry):
            return NotImplemented

        return (
            self.timestamp == other.timestamp
            and self.level == other.level
            and self.message == other.message
        )
