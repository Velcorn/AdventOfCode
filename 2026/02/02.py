from itertools import pairwise
from pathlib import Path

INPUT = Path(__file__).parent / "02-input.txt"

program = INPUT.read_text().strip()

COLORS = "roygbv"  # position on the wheel = index


def distance(a, b):
    """Steps forward around the wheel from a to b; same spot = full lap."""
    return (COLORS.index(b) - COLORS.index(a) - 1) % len(COLORS) + 1


# Part One: Total distance traveled by the robot
total_distance = sum(distance(a, b) for a, b in pairwise("r" + program))
print(f"Part One: {total_distance}")

# Part Two: Total distance traveled by the robot after rearranging program
#
