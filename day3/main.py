"""Advent of Code 2026 solution."""

import argparse
from pathlib import Path

def part1(data: list[str] | list[int]) -> int | str | None:
    """Return the answer for part 1; None means it is not implemented yet."""
    num_rows = len(data)
    num_cols = len(data[0])
    trees = [[] for _ in range(num_rows)]
    positions = {}
    count = 0
    
    for i in range(num_rows):
        for j in range(num_cols):
            if data[i][j] == "#":
                positions[(i, j)] = 1
                trees[i].append(j)
    
    for start_row in range(num_rows):
        row = trees[start_row]
        if len(row) < 2:
            continue
        
        for i in range(len(row)):
            start_col = row[i]
            for j in range(i+1, len(row)):
                end_col = row[j]
                end_row = start_row + (end_col - start_col)
                if (end_row, start_col) in positions and (end_row, end_col) in positions:
                    count += 1

    return count


def part2(data: list[str] | list[int]) -> int | str | None:
    """Return the answer for part 2; None means it is not implemented yet."""
    num_rows = len(data)
    num_cols = len(data[0])
    trees = [[] for _ in range(num_rows)]
    positions = {}
    count = 0
    
    for i in range(num_rows):
        for j in range(num_cols):
            if data[i][j] == "#":
                positions[(i, j)] = 1
                trees[i].append(j)
    
    trees_locations = list(positions)
    for i in range(len(trees_locations)):
        for j in range(i+1, len(trees_locations)):
            x1, y1 = trees_locations[i]
            x2, y2 = trees_locations[j]
            
            dx = (x2 - x1) / 2
            dy = (y2 - y1) / 2
            m1 = (x1 + x2) / 2
            m2 = (y1 + y2) / 2
                        
            if dx.is_integer():
                dx = int(dx)
            if dy.is_integer():
                dy = int(dy)
            if m1.is_integer():
                m1 = int(m1)
            if m2.is_integer():
                m2 = int(m2)
            
            location1 = (m1 - dy, m2 + dx)
            location2 = (m1 + dy, m2 - dx)
            
            if location1 in positions and location2 in positions:
                count += 1
    
    return count // 2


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
