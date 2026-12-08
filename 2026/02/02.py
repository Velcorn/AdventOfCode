from collections import Counter
from itertools import pairwise
from pathlib import Path

INPUT = Path(__file__).parent / "02-input.txt"

program = INPUT.read_text().strip()

COLORS = "roygbv"  # position on the wheel = index


def distance(a, b):
    """Steps forward around the wheel from a to b; same spot = full lap."""
    steps = (COLORS.index(b) - COLORS.index(a)) % len(COLORS)
    if steps == 0:
        return len(COLORS)
    return steps


def total_distance(program):
    # The robot starts at a red waypoint, then visits each color in order.
    stops = "r" + program
    return sum(distance(a, b) for a, b in pairwise(stops))


def rearrange(program):
    # Reds first, then always the remaining color furthest from the current one.
    remaining = Counter(program)
    rearranged = "r" * remaining.pop("r", 0)
    current = "r"
    while remaining:
        current = max(remaining, key=lambda color: distance(current, color))
        rearranged += current * remaining.pop(current)
    return rearranged


# Part One: Distance the robot travels, starting at a red waypoint
print(f"Part One: {total_distance(program)}")

# Part Two: Distance after rearranging the program (reds first, then the
# furthest remaining color each time)
print(f"Part Two: {total_distance(rearrange(program))}")
