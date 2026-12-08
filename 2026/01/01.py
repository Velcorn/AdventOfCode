from collections import Counter
from math import prod
from pathlib import Path

INPUT = Path(__file__).parent / "01-input.txt"

id_counts = Counter(map(int, INPUT.read_text().split()))

# Part One: Product of the three container IDs that appear most often
print(f"Part One: {prod(n for n, _ in id_counts.most_common(3))}")

# Part Two: Product of the three container IDs that appear least often
print(f"Part Two: {prod(n for n, _ in id_counts.most_common()[-3:])}")
