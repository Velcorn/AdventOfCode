with open("01-input.txt") as f:
    rotations = f.readlines()


dial_pointing = 50
pazar = 0  # Pointing at zero after rotation
pazac = 0  # Pointing at zero after click
for rotation in rotations:
    direction = rotation[0]
    clicks = int(rotation[1:])

    pazac += clicks // 100
    remainder = clicks % 100
    if remainder > 0:
        if direction == "R":
            if dial_pointing + remainder >= 100:
                pazac += 1
            dial_pointing = (dial_pointing + remainder) % 100
        else:
            if dial_pointing != 0 and remainder >= dial_pointing:
                pazac += 1
            dial_pointing = (dial_pointing - remainder) % 100

    if dial_pointing == 0:
        pazar += 1


# Part One: The number of times the dial is pointing at zero after any rotation
print(f'Part One: {pazar}')

# Part Two: The number of time the dial is pointing at zero after any click
print(f'Part Two: {pazac}')
