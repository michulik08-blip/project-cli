
from collections import Counter

from log_processor.models.log_entry import LogEntry


class LogAnalyzer:
    """Analyzes a collection of log entries."""

    def __init__(self, entries: list[LogEntry]):
        if not isinstance(entries, list):
            raise TypeError("Entries must be a list")

        if not all(isinstance(entry, LogEntry) for entry in entries):
            raise TypeError("All elements must be LogEntry objects")

        self._entries = entries.copy()

    def __len__(self):
        return len(self._entries)

    def __iter__(self):
        return iter(self._entries)

    def __str__(self):
        return f"LogAnalyzer: {len(self)} entries"

    def __call__(self):
        return self.count_by_level()

    def count_by_level(self):
        """Returns the number of entries for each log level."""
        return dict(Counter(entry.level for entry in self._entries))

    def find_errors(self):
        """Returns all ERROR and CRITICAL entries."""
        return [
            entry for entry in self._entries
            if entry.level in {"ERROR", "CRITICAL"}
        ]

    def get_entries(self):
        """Returns a copy of the entries."""
        return self._entries.copy()
