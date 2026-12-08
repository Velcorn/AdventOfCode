from pathlib import Path

INPUT = Path(__file__).parent / "03-input.txt"

grid = [line.strip() for line in INPUT.read_text().splitlines()]
size = len(grid)

aligned_squares = 0
all_squares = 0
# Windows of size 2 through size slide one cell at a time, left to right then top to bottom.
for window_size in range(2, size + 1):
    for top in range(size - window_size + 1):
        for left in range(size - window_size + 1):
            bottom, right = top + window_size - 1, left + window_size - 1
            # Each square corner is on a different window edge, rotation cells clockwise
            # from that edge's starting corner. Zero is grid-aligned, and window_size - 1
            # repeats it, so stop at window_size - 2.
            for rotation in range(window_size - 1):
                if (
                    grid[top][left + rotation] == "#"  # top edge
                    and grid[top + rotation][right] == "#"  # right edge
                    and grid[bottom][right - rotation] == "#"  # bottom edge
                    and grid[bottom - rotation][left] == "#"  # left edge
                ):
                    all_squares += 1
                    if rotation == 0:
                        aligned_squares += 1

# Part One: Squares with a tree on all four corners, grid-aligned only
print(f"Part One: {aligned_squares}")

# Part Two: Squares with a tree on all four corners, at any rotation
print(f"Part Two: {all_squares}")
