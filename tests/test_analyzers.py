
from datetime import datetime

from log_processor.models.log_entry import LogEntry
from log_processor.analyzers.analyzer import LogAnalyzer


def create_entries():
    return [
        LogEntry(datetime(2026, 12, 21, 10, 0), "INFO", "Started"),
        LogEntry(datetime(2026, 12, 21, 10, 1), "ERROR", "Failed"),
        LogEntry(datetime(2026, 12, 21, 10, 2), "CRITICAL", "Unavailable"),
        LogEntry(datetime(2026, 12, 21, 10, 3), "INFO", "Stopped")
    ]


def test_count_entries():
    analyzer = LogAnalyzer(create_entries())
    assert len(analyzer) == 4


def test_count_by_level():
    analyzer = LogAnalyzer(create_entries())

    assert analyzer.count_by_level() == {
        "INFO": 2,
        "ERROR": 1,
        "CRITICAL": 1
    }


def test_find_errors():
    analyzer = LogAnalyzer(create_entries())

    errors = analyzer.find_errors()

    assert len(errors) == 2
    assert all(
        entry.level in {"ERROR", "CRITICAL"}
        for entry in errors
    )


def test_analyzer_iteration():
    entries = create_entries()
    analyzer = LogAnalyzer(entries)

    assert list(analyzer) == entries


def test_analyzer_call():
    analyzer = LogAnalyzer(create_entries())

    assert analyzer() == analyzer.count_by_level()
