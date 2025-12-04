from functools import reduce
from pathlib import Path

ZERO_COUNTER = 0


def read_input(path: str) -> list[str]:
    with open(path, "r") as fr:
        return fr.readlines()


def _reduce(curr: int, new: str) -> int:
    line = new.strip()
    if line.startswith("L"):
        r = curr - int(line[1:])
    else:
        r = curr + int(line[1:])
    r %= 100
    if r == 0:
        global ZERO_COUNTER
        ZERO_COUNTER += 1
    return r


def _reduce2(curr: int, new: str) -> int:
    line = new.strip()
    val = int(line[1:])
    if line.startswith("L"):
        r = curr - val
    else:
        r = curr + val
    mod_position = r % 100
    rotations = 0

    if line.startswith("L"):
        if curr == 0:
            if val >= 100:
                rotations = 1 + (val - 100) // 100
        else:
            if val >= curr:
                rotations = 1 + (val - curr) // 100
    else:
        if curr == 0:
            if val >= 100:
                rotations = 1 + (val - 100) // 100
        else:
            if val >= (100 - curr):
                rotations = 1 + (val - (100 - curr)) // 100

    # print(f"The dial is rotated {new.strip()} to {mod_position}.")
    # print(
    #     f"Number of rotations is {rotations=} cuz {curr=}, {val=}; {abs(curr + val)}."
    # )

    global ZERO_COUNTER
    ZERO_COUNTER += rotations
    return mod_position


def solve_1(data: list[str]) -> None:
    global ZERO_COUNTER
    ZERO_COUNTER = 0
    reduce(_reduce, data, 50)
    print(f"Solution p1={ZERO_COUNTER}.")


def solve_2(data: list[str]) -> None:
    global ZERO_COUNTER
    ZERO_COUNTER = 0
    r = reduce(_reduce2, data, 50)
    print(f"Solution to p2={ZERO_COUNTER}.")


if __name__ == "__main__":
    here = Path(__file__).parent
    example_input = read_input(f"{here}/input/example.txt")
    # solve_1(example_input)
    _input = read_input(path=f"{here}/input/input.txt")
    solve_1(_input)
    # solve_2(example_input)
    solve_2(data=_input)
