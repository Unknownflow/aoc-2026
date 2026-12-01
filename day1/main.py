"""Advent of Code 2026 solution."""

import argparse
from pathlib import Path


def part1(data: list[str] | list[int]) -> int | str | None:
    """Return the answer for part 1; None means it is not implemented yet."""
    import heapq
    hashmap = {}
    heap = []
    common_count = 3
    res = 1
    
    for num in data:
        if num not in hashmap:
            hashmap[num] = 1
        else:
            hashmap[num] += 1
    
    for key, val in hashmap.items():
        heapq.heappush(heap, (-val, key))
    
    for _ in range(common_count):
        val, key = heapq.heappop(heap)
        res *= key
    
    return res


def part2(data: list[str] | list[int]) -> int | str | None:
    """Return the answer for part 2; None means it is not implemented yet."""
    import heapq
    hashmap = {}
    heap = []
    common_count = 3
    res = 1
    
    for num in data:
        if num not in hashmap:
            hashmap[num] = 1
        else:
            hashmap[num] += 1
    
    for key, val in hashmap.items():
        heapq.heappush(heap, (val, key))
    
    for _ in range(common_count):
        val, key = heapq.heappop(heap)
        res *= key
    
    return res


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
