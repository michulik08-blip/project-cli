from datetime import datetime

import pytest

from log_processor.models.log_entry import LogEntry
from log_processor.factories.filters import (
    create_level_filter,
    create_keyword_filter,
    create_date_filter
)

def create_entry():
    return LogEntry(
        datetime(2026, 12, 21, 10, 30),
        "ERROR",
        "Database connection failed"
    )


def test_level_filter():
    filter_func = create_level_filter("ERROR")

    assert filter_func(create_entry()) is True


def test_keyword_filter():
    filter_func = create_keyword_filter("database")

    assert filter_func(create_entry()) is True


def test_keyword_filter_case_insensitive():
    filter_func = create_keyword_filter("DATABASE")

    assert filter_func(create_entry()) is True


def test_date_filter():
    filter_func = create_date_filter(
        datetime(2026, 12, 21, 10, 0),
        datetime(2026, 12, 21, 11, 0)
    )

    assert filter_func(create_entry()) is True


def test_invalid_level_filter():
    with pytest.raises(ValueError):
        create_level_filter("UNKNOWN")


def test_invalid_date_range():
    with pytest.raises(ValueError):
        create_date_filter(
            datetime(2026, 12, 22),
            datetime(2026, 12, 21)
        )
