"""Advent of Code 2026 solution."""

import argparse
from pathlib import Path
from collections import deque

def valid_qr(qr: str, length: int) -> bool:
    dq = deque()
    
    for i in range(length):
        dq.append(qr[i])
    
    for i in range(length, len(qr)):
        first = dq.popleft()
        if first == qr[i]:
            dq.append(first)
        elif qr[i] == "?":
            dq.append(first)
        elif first == "?":
            dq.append(qr[i])
        else:
            return False

    return True
     

def part1(data: list[str] | list[int]) -> int | str | None:
    """Return the answer for part 1; None means it is not implemented yet."""
    total = 0
    
    for qr in data:
        for length in range(1, len(qr) + 1):
            if valid_qr(qr, length):
                total += length
                break
        
    return total


def part2(data: list[str] | list[int]) -> int | str | None:
    """Return the answer for part 2; None means it is not implemented yet."""
    total = 0
    qr = ''.join(data)
        
    for length in range(1, len(qr) + 1):
        if valid_qr(qr, length):
            total += length
            break
        
    return total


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
    parser.add_argument(
        "--integers",
        action="store_true",
        help="convert each input line to an integer",
    )
    args = parser.parse_args()
    try:
        # Keep each line's spaces and preserve blank lines for text puzzles.
        lines = args.input.read_text(encoding="utf-8").splitlines()
    except OSError as error:
        parser.error(f"Cannot read {args.input}: {error}")

    data: list[str] | list[int] = lines
    if args.integers:
        try:
            data = [int(line) for line in lines]
        except ValueError as error:
            parser.error(f"Expected one integer per line: {error}")

    for number, solve in enumerate((part1, part2), start=1):
        answer = solve(data)
        print(f"Part {number}: {answer if answer is not None else 'Not implemented'}")


if __name__ == "__main__":
    main()
