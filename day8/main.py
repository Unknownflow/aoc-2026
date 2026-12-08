"""Advent of Code 2026 solution."""

import argparse
from pathlib import Path
from collections import deque


def part1(data: list[str] | list[int]) -> int | str | None:
    """Return the answer for part 1; None means it is not implemented yet."""
    inputs = []
    for line in data:
        _, val = line.split(": ")
        inputs.append(val)
        
    seed = inputs[0]
    password_start = int(inputs[1])
    password_length = int(inputs[2])
    target_length = password_start + password_length
    length = 1
    curr_idx = 0
    
    password = []
    for letter in seed:
        password.append(letter)
            
    while len(password) < target_length:        
        for i in range(curr_idx+length-1, curr_idx-1, -1):
            password.append(password[i])
        
        if len(password) > target_length:
            return ''.join(password[password_start-1:target_length-1])
        
        length += 1
        curr_idx += 1
    
    return ""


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

    for number, solve in enumerate((part2, part2), start=1):
        answer = solve(data)
        print(f"Part {number}: {answer if answer is not None else 'Not implemented'}")


if __name__ == "__main__":
    main()
