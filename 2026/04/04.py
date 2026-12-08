from pathlib import Path

INPUT = Path(__file__).parent / "04-input.txt"

barcodes = INPUT.read_text().split()


def fits(barcode, length):
    # Instruction i prints positions i, i + length, i + 2 * length, ...,
    # so the known colors at those positions must all be the same.
    for i in range(length):
        colors = set(barcode[i::length]) - {"?"}
        if len(colors) > 1:
            return False
    return True


def fewest_instructions(barcode):
    # A pattern can't hold more colors than it has instructions,
    # so start at the number of distinct known colors.
    known_colors = len(set(barcode) - {"?"})
    for length in range(max(known_colors, 1), len(barcode) + 1):
        if fits(barcode, length):
            return length


# Part One: Fewest instructions to reprint each barcode on its own, summed
print(f"Part One: {sum(fewest_instructions(barcode) for barcode in barcodes)}")

# Part Two: Fewest instructions to reprint all barcodes joined into one
print(f"Part Two: {fewest_instructions(''.join(barcodes))}")
