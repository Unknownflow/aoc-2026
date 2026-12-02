"""Advent of Code 2026 solution."""

import argparse
from pathlib import Path

TOTAL_COLORS = 6
colors = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

def part1(data: list[str] | list[int]) -> int | str | None:
    """Return the answer for part 1; None means it is not implemented yet."""
    total_dist = 0
    curr_pos = 'r'
        
    for dest in data[0]:
        if colors[dest] > colors[curr_pos]:
            total_dist += colors[dest] - colors[curr_pos]
        else:
            total_dist += TOTAL_COLORS - colors[curr_pos] + colors[dest]
             
        curr_pos = dest
            
    return total_dist


def part2(data: list[str] | list[int]) -> int | str | None:
    """Return the answer for part 2; None means it is not implemented yet."""
    total_dist = 0
    curr_pos = 'r'
    possible_dest = {}
        
    for dest in data[0]:
        if dest in possible_dest:
            possible_dest[dest] += 1
        else:
            possible_dest[dest] = 1
        
    for dest in ['r', 'v', 'b', 'g', 'y', 'o']:
        if dest in possible_dest:
            if dest == curr_pos:
                total_dist += TOTAL_COLORS * possible_dest[dest]
                continue
            
            if colors[dest] > colors[curr_pos]:
                total_dist += colors[dest] - colors[curr_pos]
            else:
                total_dist += TOTAL_COLORS - colors[curr_pos] + colors[dest]
            
            total_dist += TOTAL_COLORS * (possible_dest[dest] - 1)
            curr_pos = dest

    return total_dist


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
