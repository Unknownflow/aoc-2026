"""Advent of Code 2026 solution."""

import argparse
from pathlib import Path
from collections import deque
from math import sqrt

def part1(data: list[str] | list[int]) -> int | str | None:
    """Return the answer for part 1; None means it is not implemented yet."""
    adj_list = {}
    corners = []
    
    for line in data:
        start, all_end = line.split("-")
        all_end = all_end.split(",")
        for end in all_end:
            if start in adj_list:
                adj_list[start].append(end)
            else:
                adj_list[start] = [end]
            
            if end in adj_list:
                adj_list[end].append(start)
            else:
                adj_list[end] = [start]
                
    # find all 4 corners, which only has 2 outgoing edges
    for point, edges in adj_list.items():
        if len(edges) == 2:
            corners.append(point)
    
    target = int(sqrt(len(adj_list)) - 1)
    candidates = None
    for corner in corners:
        dist = {corner: 0}
        queue = deque([corner])
        at_target = set()
        
        # calculate the dist of each point from the corner
        while queue:
            curr = queue.popleft()
            d = dist[curr]
            
            if d == target:
                at_target.add(curr)
                continue
            
            for edge in adj_list[curr]:
                if edge not in dist:
                    dist[edge] = d + 1
                    queue.append(edge)
        
        if candidates is None:
            candidates = at_target
        else:
            candidates = candidates & at_target

    return candidates.pop()


def part2(data: list[str] | list[int]) -> int | str | None:
    """Return the answer for part 2; None means it is not implemented yet."""
    return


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
