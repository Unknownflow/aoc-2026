# Advent of Code 2026

My Python and C++ solutions to [Advent of Code 2026](https://adventofcode.com/2026).
This repository is a personal record of my progress and the approaches I take
as I work through the puzzles.

## Repository structure

Each day's solutions live in their own folder. Python implementations use
`main.py` for both parts, while C++ implementations use separate `part1.cpp`
and `part2.cpp` files.

```text
aoc/
├── day1/
│   ├── main.py         # Python: both parts
│   ├── part1.cpp       # C++: part 1
│   └── part2.cpp       # C++: part 2
├── day2/
│   └── main.py
├── day3/
│   └── main.py
├── day4/
│   └── main.py
├── .gitignore
├── pyproject.toml      # Project metadata and Python version
└── README.md
```

Further solutions will follow the same daily folder layout.
Personal puzzle inputs and optional example inputs are stored
locally as `input.txt` and `example.txt` beside each day's script; they are not
included in this repository.

## Running solutions

The implementations use their language's standard library, with no additional
library dependencies. The commands below are for Windows PowerShell.

### Python

Requires **Python 3.12 or newer**.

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

The Python `part1` and `part2` functions return their respective answers, which
are printed when the script runs.

### C++

The commands below use [GCC's `g++` compiler](https://gcc.gnu.org/onlinedocs/gcc/Invoking-GCC.html)
with C++17 enabled. From the repository root, enter the day's folder, compile
each part, and run the executables:

```powershell
cd day1
g++ -std=c++17 -O2 part1.cpp -o part1.exe
g++ -std=c++17 -O2 part2.cpp -o part2.exe
.\part1.exe
.\part2.exe
```

The C++ programs read `input.txt` from the current working folder and print
their answers independently. Keep the input file in the day's folder and run
the executables from there. To use example input, save it locally as
`input.txt` before running.
