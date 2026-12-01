# Advent of Code - 1 December 2026
# -----------------------------------------------
# Puzzle | https://adventofcode.com/2026/day/1
# Input  | https://adventofcode.com/2026/day/1/input
# -----------------------------------------------

# IMPORTS ---------------------------------------
from pathlib import Path

# -----------------------------------------------

# INITS / PUZZLE SCOPED VARS --------------------
input = Path("./bin/y2026/input_d1.txt").read_text(encoding="utf-8").split("\n")

# -----------------------------------------------


# PART 1 ----------------------------------------
def part_1() -> int:
  id_count = {}

  for _, v in enumerate(input):
    if v in id_count:
      id_count[v] += 1
    else:
      id_count[v] = 1

  # commonality vars
  top1val = 0
  top2val = -1
  top3val = -2

  top1key = 0
  top2key = 0
  top3key = 0

  for key, value in id_count.items():
    # greater than highest value
    if value > top1val:
      # second becomes new third
      top3key = top2key
      top3val = top2val

      # first becomes new second
      top2key = top1key
      top2val = top1val

      # finally first is overwritten
      top1key = key
      top1val = value

    # greater than second highest value
    elif value > top2val:
      # second becomes new third
      top3key = top2key
      top3val = top2val

      # and second is overwritten
      top2key = key
      top2val = value

    elif value > top3val:
      # is just overwritten, nothing else to shift
      top3key = key
      top3val = value

    else:
      continue

  return int(top1key) * int(top2key) * int(top3key)


# -----------------------------------------------


# PART 2 ----------------------------------------
def part_2() -> int:
  id_count = {}

  for _, v in enumerate(input):
    if v in id_count:
      id_count[v] += 1
    else:
      id_count[v] = 1

  # commonality vars
  bottom1val = 300
  bottom2val = 200
  bottom3val = 100

  bottom1key = 0
  bottom2key = 0
  bottom3key = 0

  for key, value in id_count.items():
    if value < bottom3val and value > bottom2val:
      # 3 is just overwritten, nothing else to shift
      bottom3key = key
      bottom3val = value

    elif value < bottom2val and value >= bottom1val:
      #  2>3 2 gets overwritten
      bottom3key = bottom2key
      bottom3val = bottom2val

      bottom2key = key
      bottom2val = value

    elif value < bottom1val:
      # 2>3 1>2,1 gets overwritten
      bottom3key = bottom2key
      bottom3val = bottom2val

      bottom2key = bottom1key
      bottom2val = bottom1val

      bottom1key = key
      bottom1val = value

  return int(bottom1key) * int(bottom2key) * int(bottom3key)


# -----------------------------------------------
