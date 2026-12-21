
import argparse
import sys
from pathlib import Path

# Allows importing the package from the src directory.
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.log_processor.analyzers.analyzer import LogAnalyzer
from src.log_processor.decorators.decorators import log_calls
from src.log_processor.factories.filters import (
    create_keyword_filter,
    create_level_filter
)
from src.log_processor.logger import setup_logging
from src.log_processor.models.log_entry import LogEntry
from src.log_processor.pipeline.processor import LogProcessor


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Log Processor — log file analysis utility"
    )

    parser.add_argument(
        "-i", "--input",
        type=Path,
        default=Path("data/input.txt"),
        help="Path to the input log file"
    )

    parser.add_argument(
        "-o", "--output",
        type=Path,
        default=Path("data/app.log"),
        help="Path to the output file"
    )

    parser.add_argument(
        "-m", "--mode",
        choices=["process", "analyze", "stats"],
        default="process",
        help="Processing mode"
    )

    parser.add_argument(
        "--level",
        choices=["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"],
        help="Filter entries by log level"
    )

    parser.add_argument(
        "--keyword",
        help="Filter entries by a keyword in the message"
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose logging"
    )

    return parser.parse_args()


def read_log_file(file_path: Path, logger):
    if not file_path.exists():
        raise FileNotFoundError(f"Input file not found: {file_path}")

    entries = []

    with file_path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            if not line.strip():
                continue

            try:
                entries.append(LogEntry.from_line(line))
            except (ValueError, TypeError) as error:
                logger.warning(
                    "Skipping invalid line %d: %s",
                    line_number,
                    error
                )

    logger.info("Loaded %d valid log entries", len(entries))
    return entries


def save_entries(entries: list[LogEntry], file_path: Path):
    file_path.parent.mkdir(parents=True, exist_ok=True)

    with file_path.open("w", encoding="utf-8") as file:
        for entry in entries:
            file.write(f"{entry}\n")


def apply_filters(entries, args):
    filters = []

    if args.level:
        filters.append(create_level_filter(args.level))

    if args.keyword:
        filters.append(create_keyword_filter(args.keyword))

    processor = LogProcessor(filters)
    return processor.process(entries)


def print_statistics(analyzer: LogAnalyzer):
    statistics = analyzer.count_by_level()

    print("\nLog statistics:")
    if not statistics:
        print("No log entries found.")
        return

    for level, count in sorted(statistics.items()):
        print(f"{level}: {count}")

    print(f"Total: {len(analyzer)}")


@log_calls
def main():
    args = parse_arguments()

    logger = setup_logging(
        Path("data/app.log"),
        verbose=args.verbose
    )

    try:
        entries = read_log_file(args.input, logger)
        filtered_entries = apply_filters(entries, args)

        if args.mode == "process":
            save_entries(filtered_entries, args.output)
            logger.info(
                "Saved %d entries to %s",
                len(filtered_entries),
                args.output
            )

        elif args.mode == "analyze":
            analyzer = LogAnalyzer(filtered_entries)
            errors = analyzer.find_errors()

            save_entries(errors, args.output)

            print(f"Found {len(errors)} error entries.")
            print(f"Results saved to: {args.output}")

        elif args.mode == "stats":
            analyzer = LogAnalyzer(filtered_entries)
            print_statistics(analyzer)

    except (FileNotFoundError, PermissionError, OSError) as error:
        logger.error("%s", error)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
