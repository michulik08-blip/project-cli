
from datetime import datetime

from log_processor.models.log_entry import LogEntry


def create_level_filter(level: str):
    if level not in LogEntry.VALID_LEVELS:
        raise ValueError("Invalid log level")

    def level_filter(entry: LogEntry):
        return entry.level == level

    return level_filter


def create_keyword_filter(keyword: str):
    if not isinstance(keyword, str) or not keyword:
        raise ValueError("Keyword must be a non-empty string")

    def keyword_filter(entry: LogEntry):
        return keyword.lower() in entry.message.lower()

    return keyword_filter


def create_date_filter(start: datetime, end: datetime):
    if not isinstance(start, datetime) or not isinstance(end, datetime):
        raise TypeError("Dates must be datetime objects")

    if start > end:
        raise ValueError("Start date cannot be later than end date")

    def date_filter(entry: LogEntry):
        return start <= entry.timestamp <= end

    return date_filter
