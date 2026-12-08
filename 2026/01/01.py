from collections import Counter
from math import prod
from pathlib import Path

INPUT = Path(__file__).parent / "01-input.txt"

ids = list(map(int, INPUT.read_text().split()))

# Part One: Product of the 3 most common IDs
id_counts = Counter(ids)
print(f"Part One: {prod(id for id, _ in id_counts.most_common(3))}")

# Part Two: Product of the 3 least common IDs
print(f"Part Two: {prod(id for id, _ in id_counts.most_common()[-3:])}")
