from collections import Counter
from math import prod
from pathlib import Path

INPUT = Path(__file__).parent / "01-input.txt"

id_counts = Counter(map(int, INPUT.read_text().split()))
# Container IDs from most to least common
ranked_ids = [container_id for container_id, _count in id_counts.most_common()]

# Part One: Product of the three container IDs that appear most often
print(f"Part One: {prod(ranked_ids[:3])}")

# Part Two: Product of the three container IDs that appear least often
print(f"Part Two: {prod(ranked_ids[-3:])}")
