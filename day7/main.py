"""Advent of Code 2026 solution."""

import argparse
from pathlib import Path


def parse_coords(coords: str) -> tuple:
    x, y = coords.split(",")
    x = int(x)
    y = int(y)
    return (x, y)


def find_mid_point(coords1: tuple, coords2: tuple) -> tuple:
    new_x = (coords1[0] + coords2[0]) // 2
    new_y = (coords1[1] + coords2[1]) // 2
    return (new_x, new_y)


def find_end_point(coords: tuple, mid_point: tuple) -> tuple:
    diff = (mid_point[0] - coords[0], mid_point[1] - coords[1])
    return calculate_new_position(mid_point, diff)    


def calculate_new_position(coords: tuple, offset: tuple) -> tuple:
    return (coords[0] + offset[0], coords[1] + offset[1])


def invert_offset(offset: tuple) -> tuple:
    return (-offset[0], -offset[1])


def part1(data: list[str] | list[int]) -> int | str | None:
    """Return the answer for part 1; None means it is not implemented yet."""
    locations = {}
    between_instructions = []
    from_instructions = []
    
    for line in data:
        point, instruction = line.split(" is ")
        if "at" in instruction:
            coords = instruction[3:]
            locations[point] = parse_coords(coords)
        elif "from" in instruction:
            offset, other_point = instruction.split(" from ")
            from_instructions.append((other_point, parse_coords(offset), point))
        elif "between" in instruction:
            start, end = instruction.strip("between ").split(" and ")
            between_instructions.append((start, point, end))

    while len(between_instructions) > 0 and len(from_instructions) > 0:
        start = 0
        end = len(from_instructions)
        
        while start < end:
            point_a, offset, point_b = from_instructions[start]
            if point_a in locations:
                location_a = locations[point_a]
                locations[point_b] = calculate_new_position(location_a, offset)
                from_instructions.pop(start)
                end -= 1
            elif point_b in locations:
                location_b = locations[point_b]
                locations[point_a] = calculate_new_position(location_b, invert_offset(offset))
                from_instructions.pop(start)
                end -= 1
            else:
                start += 1
                
        start = 0
        end = len(between_instructions)
        while start < end:
            point_a, point_b, point_c = between_instructions[start]
            if point_a in locations and point_c in locations:
                locations[point_b] = find_mid_point(locations[point_a], locations[point_c])
                between_instructions.pop(start)
                end -= 1
            elif point_a in locations and point_b in locations:
                locations[point_c] = find_end_point(locations[point_a], locations[point_b])
                between_instructions.pop(start)
                end -= 1
            elif point_b in locations and point_c in locations:
                locations[point_a] = find_end_point(locations[point_c], locations[point_b])
                between_instructions.pop(start)
                end -= 1
            else:
                start += 1
                
        if "SHOVEL" in locations:
            return locations["SHOVEL"]
        
    return locations["SHOVEL"]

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
