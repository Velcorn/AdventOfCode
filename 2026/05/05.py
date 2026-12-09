import re
from pathlib import Path

INPUT = Path(__file__).parent / "05-input.txt"

MAX_DISPLAY = 9999  # the screen shows at most 4 digits


def parse_button(token):
    match token:
        case "oct":  # digits of the octal representation
            return lambda v: int(f"{v:o}")
        case "bksp":  # remove the rightmost digit (one digit left -> 0)
            return lambda v: v // 10
        case _ if "->" in token:  # replace every A with B
            a, b = token.split("->")
            return lambda v: int(str(v).replace(a, b))
        case _ if token[0] == "*":
            return lambda v: v * int(token[1:])
        case _ if token[0] == "/":  # rounded down
            return lambda v: v // int(token[1:])
        case _:  # append A (a 0 display is replaced by A)
            return lambda v: int(token) if v == 0 else int(f"{v}{token}")


buttons = [parse_button(t) for t in re.findall(r"\[([^\]]+)\]", INPUT.read_text())]


def press_all(values):
    """Every value reachable from `values` with one more press.
    A press that would exceed the display does nothing."""
    return {n for v in values for press in buttons if (n := press(v)) <= MAX_DISPLAY}


# Part One: Sum of all possible results of 3 button presses
values = {0}
for _ in range(3):
    values = press_all(values)
print(f"Part One: {sum(values)}")

# Part Two: Sum of all possible values with unlimited presses (max 4 digits);
# keep pressing, only expanding values not seen before, until nothing is new
seen = new = {0}
while new:
    new = press_all(new) - seen
    seen |= new
print(f"Part Two: {sum(seen)}")
