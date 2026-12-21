
from datetime import datetime

import pytest

from log_processor.models.log_entry import LogEntry


def test_create_log_entry():
    timestamp = datetime(2026, 12, 21, 10, 30)
    entry = LogEntry(timestamp, "ERROR", "Connection failed")

    assert entry.timestamp == timestamp
    assert entry.level == "ERROR"
    assert entry.message == "Connection failed"


def test_invalid_timestamp():
    with pytest.raises(TypeError):
        LogEntry("2026-12-21", "ERROR", "Failure")


def test_invalid_level():
    with pytest.raises(ValueError):
        LogEntry(datetime.now(), "UNKNOWN", "Failure")


def test_empty_message():
    with pytest.raises(ValueError):
        LogEntry(datetime.now(), "ERROR", " ")


def test_from_line():
    entry = LogEntry.from_line(
        "2026-12-21 10:30:00 ERROR Connection failed"
    )

    assert entry.level == "ERROR"
    assert entry.message == "Connection failed"


def test_from_line_invalid_format():
    with pytest.raises(ValueError):
        LogEntry.from_line("Invalid log line")


def test_from_dict():
    entry = LogEntry.from_dict({
        "timestamp": "2026-12-21T10:30:00",
        "level": "INFO",
        "message": "Application started"
    })

    assert entry.level == "INFO"
    assert entry.message == "Application started"


def test_string_representation():
    entry = LogEntry(
        datetime(2026, 12, 21, 10, 30),
        "INFO",
        "Started"
    )

    assert str(entry) == "2026-12-21 10:30:00 INFO Started"


def test_equality():
    timestamp = datetime(2026, 12, 21, 10, 30)

    first = LogEntry(timestamp, "INFO", "Started")
    second = LogEntry(timestamp, "INFO", "Started")

    assert first == second
