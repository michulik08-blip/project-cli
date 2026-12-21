
from log_processor.decorators.decorators import (
    log_calls,
    count_calls,
    measure_time
)
from log_processor.models.log_entry import LogEntry


class LogProcessor:
    """Processes log entries using a sequence of filters."""

    def __init__(self, filters=None):
        self._filters = filters.copy() if filters else []

    def add_filter(self, filter_func):
        if not callable(filter_func):
            raise TypeError("Filter must be callable")

        self._filters.append(filter_func)

    @log_calls
    @count_calls
    @measure_time
    def process(self, entries: list[LogEntry]):
        result = entries.copy()

        for filter_func in self._filters:
            result = [
                entry for entry in result
                if filter_func(entry)
            ]

        return result
