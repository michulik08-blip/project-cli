
from datetime import datetime

import pytest

from log_processor.models.log_entry import LogEntry
from log_processor.pipeline.processor import LogProcessor


def create_entries():
    return [
        LogEntry(datetime(2026, 12, 21, 10, 0), "INFO", "Started"),
        LogEntry(datetime(2026, 12, 21, 10, 1), "ERROR", "Failed"),
        LogEntry(datetime(2026, 12, 21, 10, 2), "INFO", "Stopped")
    ]


def test_processor_without_filters():
    entries = create_entries()
    processor = LogProcessor()

    assert processor.process(entries) == entries


def test_processor_with_filter():
    entries = create_entries()
    processor = LogProcessor([
        lambda entry: entry.level == "ERROR"
    ])

    result = processor.process(entries)

    assert len(result) == 1
    assert result[0].level == "ERROR"


def test_add_filter():
    processor = LogProcessor()
    processor.add_filter(lambda entry: entry.level == "INFO")

    assert len(processor._filters) == 1


def test_add_invalid_filter():
    processor = LogProcessor()

    with pytest.raises(TypeError):
        processor.add_filter("not a function")
