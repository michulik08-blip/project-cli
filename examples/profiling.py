
import sys
from pathlib import Path
from datetime import datetime, timedelta
from timeit import timeit
import cProfile
import pstats

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from log_processor.models.log_entry import LogEntry
from log_processor.analyzers.analyzer import LogAnalyzer
from log_processor.pipeline.processor import LogProcessor
from log_processor.factories.filters import create_level_filter


def create_test_data(size=10_000):
    entries = []

    for i in range(size):
        level = ["INFO", "WARNING", "ERROR", "DEBUG"][i % 4]

        entries.append(
            LogEntry(
                datetime(2026, 1, 1) + timedelta(seconds=i),
                level,
                f"Test log message number {i}"
            )
        )

    return entries


def main():
    entries = create_test_data()
    analyzer = LogAnalyzer(entries)

    processor = LogProcessor([
        create_level_filter("ERROR")
    ])

    print("TIMEIT RESULTS")
    print("-" * 40)

    operations = {
        "Count by level": lambda: analyzer.count_by_level(),
        "Find errors": lambda: analyzer.find_errors(),
        "Pipeline filtering": lambda: processor.process(entries),
    }

    for name, operation in operations.items():
        elapsed = timeit(operation, number=100)

        print(f"{name}: {elapsed:.6f} seconds (100 runs)")

    print("\nCPROFILE RESULTS")
    print("-" * 40)

    profiler = cProfile.Profile()
    profiler.enable()

    processor.process(entries)

    profiler.disable()

    stats = pstats.Stats(profiler)
    stats.sort_stats("cumulative")
    stats.print_stats(10)


if __name__ == "__main__":
    main()
