# Advent of Code - 1 December 2025
# -----------------------------------------------
# Puzzle | https://adventofcode.com/2025/day/1
# Input  | https://adventofcode.com/2025/day/1/input
# -----------------------------------------------

# IMPORTS ---------------------------------------
from pathlib import Path

# -----------------------------------------------

# INITS / PUZZLE SCOPED VARS --------------------
input = Path("./bin/y2025/input_d1.txt").read_text(encoding="utf-8").split("\n")

# -----------------------------------------------


# PART 1 ----------------------------------------
def part_1() -> int:
  counter = 0
  dial = 50

  for _, v in enumerate(input):
    if not v:
      continue

    # note: the vector line from incredibles was in my head while writing this
    magnitude = int(v[1:]) % 100
    direction = v[0]

    if direction == "L":
      dial = dial + magnitude
      if dial > 99:
        dial -= 100

    else:
      dial = dial - magnitude
      if dial < 0:
        dial += 100

    if dial == 0:
      counter += 1

  return counter


# -----------------------------------------------


# PART 2 ----------------------------------------
def part_2() -> int:

  counter = 0
  dial = 50

  for _, v in enumerate(input):
    if not v:
      continue

    magnitude = int(v[1:])
    direction = v[0]

    for _ in range(magnitude):
      if direction == "L":
        dial += 1
      else:
        dial -= 1

      if dial > 99:
        dial -= 100

      if dial < 0:
        dial += 100

      if dial == 0:
        counter += 1

  return int(counter)


# -----------------------------------------------
