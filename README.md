# Advent of Code 2026

My Python solutions to [Advent of Code 2026](https://adventofcode.com/2026).
This repository is a personal record of my progress and the approaches I take
as I work through the puzzles.

## Repository structure

Each day's solution lives in its own folder, with `main.py` containing the
code for both parts.

```text
aoc/
├── day1/
│   └── main.py         # Day 1
├── .gitignore
├── pyproject.toml      # Project metadata and Python version
└── README.md
```

Further solutions will follow the same layout: `day2/main.py`, `day3/main.py`,
and so on. Personal puzzle inputs and optional example inputs are stored
locally as `input.txt` and `example.txt` beside each day's script; they are not
included in this repository.

## Running a solution

The solutions use **Python 3.12 or newer** and the standard library, with no
additional dependencies.

From the repository root, run a day's script:

```powershell
python day1/main.py
```

Each script reads `input.txt` from its own folder by default. An alternative
input file can be supplied explicitly:

```powershell
python day1/main.py day1/example.txt
```

Input is parsed into a list of strings, one per line. For numeric input, use
`--integers` to pass a list of integers to both solution functions:

```powershell
python day1/main.py --integers
```

Integer mode expects one number per line. Text mode preserves spaces and blank
lines within the input.

Each day's `part1` and `part2` functions return their respective answers, which
are printed when the script runs.
