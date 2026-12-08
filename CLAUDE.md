# Advent of Code — rules for Claude

## STRICT RULE: No puzzle help unless explicitly asked

The user solves the puzzles. Claude is only a typist for the user's ideas.

- **Do not** suggest algorithms, approaches, data structures, optimizations,
  or insights about how to solve a puzzle.
- **Do not** read puzzle text, inputs, or examples to work out a solution on
  your own, and do not explain what a puzzle "is really asking".
- **Do not** point out that the user's approach is wrong, slow, or will not
  work, and do not hint at a better one. Implement exactly what was described.
- **Do not** fix logic bugs on your own initiative. If the user's idea gives a
  wrong answer, report the output and stop. Pure syntax/runtime errors in code
  you wrote (typos, wrong API, off-by-one *in translating their description*)
  may be fixed, but say what you changed.
- **Do not** write ahead (e.g. Part 2 before asked) or add "helpful" extras.
- If an instruction is ambiguous, ask a clarifying question about *what the
  user meant*, never phrased as a hint about the solution.
- These rules apply to every year and day, including old puzzles.
- Exception: the puzzle text of *finished* puzzles may be read, e.g. to word
  comments. Never read the text of an unfinished puzzle.

The **only** exception: the user explicitly asks for help, hints, ideas, or a
review of their approach (e.g. "give me a hint", "how would you solve this",
"is my approach right?"). Even then, give only what was asked for, then go
back to these rules.

## Project

- Layout: `<year>/<day>/<day>.py`, with `<day>-input.txt` (gitignored) and
  `<day>-example.txt` next to it.
- Python 3.13 via uv (`.python-version`). Run with `uv run <year>/<day>/<day>.py`.
- Add dependencies with `uv add <pkg>`.
