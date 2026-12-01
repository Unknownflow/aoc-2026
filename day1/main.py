"""Advent of Code 2026 solution starter."""

import argparse
from pathlib import Path


def part1(data: str) -> int | str | None:
    """Return the answer for part 1; None means it is not implemented yet."""
    return None


def part2(data: str) -> int | str | None:
    """Return the answer for part 2; None means it is not implemented yet."""
    return None


def main() -> None:
    script = Path(__file__)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "input",
        nargs="?",
        type=Path,
        default=script.with_name("input.txt"),
        help="input file (default: input.txt beside this script)",
    )
    args = parser.parse_args()
    try:
        # Preserve whitespace: some puzzles use spaces and blank lines as data.
        data = args.input.read_text(encoding="utf-8")
    except OSError as error:
        parser.error(f"Cannot read {args.input}: {error}")

    for number, solve in enumerate((part1, part2), start=1):
        answer = solve(data)
        print(f"Part {number}: {answer if answer is not None else 'Not implemented'}")


if __name__ == "__main__":
    main()
