from collections import Counter
from itertools import pairwise
from pathlib import Path

INPUT = Path(__file__).parent / "02-input.txt"

program = INPUT.read_text().strip()

COLORS = "roygbv"  # position on the wheel = index


def distance(a, b):
    """Steps forward around the wheel from a to b; same spot = full lap."""
    return (COLORS.index(b) - COLORS.index(a) - 1) % len(COLORS) + 1


def total_distance(seq):
    return sum(distance(a, b) for a, b in pairwise("r" + seq))


# Part One: Total distance traveled by the robot
print(f"Part One: {total_distance(program)}")

# Part Two: Start with all rs, then repeatedly append all of the remaining
# color furthest from the current one, until none are left.
remaining = Counter(program)
current = "r"
rearranged = "r" * remaining.pop("r", 0)
while remaining:
    current = max(remaining, key=lambda c: distance(current, c))
    rearranged += current * remaining.pop(current)

print(f"Part Two: {total_distance(rearranged)}")
