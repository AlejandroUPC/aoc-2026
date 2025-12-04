#!/bin/sh

# Usage: ./make-day.sh <day_number>

if [ -z "$1" ]; then
    echo "Usage: $0 <day_number>"
    exit 2
fi

PAD=$(printf "%02d" "$1")
DIR="days/d${PAD}"

if [ -d "$DIR" ]; then
    echo "Day $1 (dir $DIR) already exists"
    exit 1
fi

mkdir -p "$DIR/input"
touch "$DIR/__init__.py"
cat > "$DIR/sol.py" << 'PY'
from __future__ import annotations

from pathlib import Path
from functools import reduce


def read_input(path: str) -> list[str]:
    with open(path, "r") as fr:
        return fr.readlines()


def _reduce(curr: int, new: str) -> int:
    line = new.strip()
    if line.startswith("L"):
        return curr - int(line[1:])
    return curr + int(line[1:])


def solve(data: list[str]) -> None:
    # TODO: implement solution
    print(reduce(_reduce, data, 50))


if __name__ == "__main__":
    here = Path(__file__).parent
    example_input = read_input(str(here / "input/example.txt"))
    solve(example_input)
PY
echo "Templated folder for day $1 at $DIR"
exit 0
