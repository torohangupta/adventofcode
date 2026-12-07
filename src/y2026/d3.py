# Advent of Code - 3 December 2026
# -----------------------------------------------
# Puzzle | https://adventofcode.com/2026/day/3
# Input  | https://adventofcode.com/2026/day/3/input
# -----------------------------------------------

# IMPORTS ---------------------------------------
from pathlib import Path

# -----------------------------------------------

# INITS / PUZZLE SCOPED VARS --------------------
input = Path("./bin/y2026/input_d3.txt").read_text(encoding="utf-8")
input = [[*i] for i in input.strip().split("\n")]

# -----------------------------------------------


# PART 1 ----------------------------------------
def part_1() -> int:
  size = len(input)
  square_ct = 0

  # note: we don't want to look at the last row because there's nothing there to expand to
  for y in range(size - 1):
    for x in range(size - 1):
      # if an octothorp exists...
      if input[y][x] == "#":
        # ... find the distance to the closest edge and then we will go diagonally
        distx = size - x
        disty = size - y
        closest = min(distx, disty)

        # go diagonally...
        for i in range(1, closest):
          tr = input[y][x + i]  # top right
          bl = input[y + i][x]  # bottom left
          br = input[y + i][x + i]  # bottom right

          # if they all are an octothorp, that's a square!
          if tr == "#" and bl == "#" and br == "#":
            square_ct += 1

  return square_ct


# -----------------------------------------------


# PART 2 ----------------------------------------
def part_2() -> int:
  size = len(input)
  square_ct = 0

  # note: we don't want to look at the last row because there's nothing there to expand to
  for y in range(size - 1):
    for x in range(size - 1):
      # if an octothorp exists...
      if input[y][x] == "#":
        # ... find the distance to the closest edge and then we will go diagonally
        distx = size - x
        disty = size - y
        closest = min(distx, disty)
        # furthest = max(distx, disty)

        # go diagonally...
        for diag_len in range(1, closest):
          # top right
          tr = input[y][x + diag_len]

          # bottom left
          bl = input[y + diag_len][x]

          # bottom right
          br = input[y + diag_len][x + diag_len]

          # if they all are an octothorp, that's a square!
          if tr == "#" and bl == "#" and br == "#":
            square_ct += 1

        # and now theses bitches want me to check for rotated squares
        for offset_b in range(1, size - y):
          for offset_a in range(1, size - x):
            if (
              # "top right"
              y + offset_b >= size
              or x + offset_a >= size
              # "bottom left"
              or y + offset_a >= size
              or x - offset_b < 0
              # "bottom right"
              or y + offset_a + offset_b >= size
              or x + offset_a - offset_b >= size
            ):
              continue

            # "top right"
            tr = input[y + offset_b][x + offset_a]

            # "bottom left"
            bl = input[y + offset_a][x - offset_b]

            # "bottom right"
            br = input[y + offset_a + offset_b][x + offset_a - offset_b]

            # if they all are an octothorp, that's a (rotated) square
            if tr == "#" and bl == "#" and br == "#":
              square_ct += 1

  return square_ct


# -----------------------------------------------
