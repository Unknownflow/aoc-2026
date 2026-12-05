"""Advent of Code 2026 solution."""

import argparse
from pathlib import Path


LIMIT = 9999

def apply_part1(command: str, input: int) -> int:
    if command == "bksp":
        return input // 10
    elif command == "oct":
        return int(oct(input)[2:])
    elif '->' in command:
        old, new = command.split("->")
        return int(str(input).replace(old, new))
    elif '/' == command[0]:
        return input // int(command[1:])
    elif '*' == command[0]:
        return input * int(command[1:])
    else:
        return int(f"{input}{command}")


def apply_part2(command: str, input: int) -> int:
    result = apply_part1(command, input)
    if result > LIMIT:
        return input
    else:
        return result


def part1(data: list[str] | list[int]) -> int | str | None:
    """Return the answer for part 1; None means it is not implemented yet."""
    buttons = data[0].split(" ")
    length = len(buttons)
    seen = set()
    frontier = {0}
    
    for i in range(length):
        button = buttons[i]
        buttons[i] = button[1:len(button)-1] # strip square brackets
        
    for _ in range(3):
        frontier = {apply_part1(b, v) for v in frontier for b in buttons}
        seen |= frontier

    return sum(seen)


def part2(data: list[str] | list[int]) -> int | str | None:
    """Return the answer for part 2; None means it is not implemented yet."""
    buttons = data[0].split(" ")
    length = len(buttons)
    seen = set()
    frontier = {0}

    for i in range(length):
        button = buttons[i]
        buttons[i] = button[1:len(button)-1] # strip square brackets
        
    while frontier:
        frontier = {apply_part2(b, v) for v in frontier for b in buttons} - seen
        seen |= frontier

    return sum(seen)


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
