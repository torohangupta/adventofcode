# Advent of Code - 7 December 2026
# -----------------------------------------------
# Puzzle | https://adventofcode.com/2026/day/7
# Input  | https://adventofcode.com/2026/day/7/input
# -----------------------------------------------

# IMPORTS ---------------------------------------
from collections import deque
from pathlib import Path

# -----------------------------------------------

# INITS / PUZZLE SCOPED VARS --------------------
input = Path("./bin/y2026/input_d7.txt").read_text(encoding="utf-8").strip().split("\n")


def process_exact(instruction: str) -> dict:
  [name, coords] = instruction.strip().split(" is at ")
  coords = [int(c) for c in coords.split(",")]

  return {"name": name, "coords": coords}


def process_offset(instruction: str) -> dict:
  [name, remaining] = instruction.strip().split(" is ")
  [offset, start] = remaining.split(" from ")
  offset = [int(c) for c in offset.split(",")]

  return {"name": name, "start": start, "offset": offset, "type": "offset"}


def process_between(instruction: str) -> dict:
  [name, remaining] = instruction.strip().split(" is between ")
  [a, b] = remaining.split(" and ")

  return {"name": name, "a": a, "b": b, "type": "between"}


# -----------------------------------------------


# PART 1 ----------------------------------------
def part_1() -> str:

  known = {}
  unknown = {}

  for _, instruction in enumerate(input):
    line = instruction.strip()
    if "is at" in line:
      processed_instruction = process_exact(line)
      known[processed_instruction["name"]] = processed_instruction["coords"]
    elif "from" in line:
      processed_instruction = process_offset(line)
      unknown[processed_instruction["name"]] = processed_instruction
    else:
      processed_instruction = process_between(line)
      unknown[processed_instruction["name"]] = processed_instruction

  unknown_keys = deque(unknown.keys())

  while unknown_keys:
    progressed = False
    for _ in range(len(unknown_keys)):
      name = unknown_keys.popleft()
      instruction = unknown[name]

      if instruction["type"] == "offset":
        start = instruction["start"]
        if start in known:
          [x, y] = known[start]
          [dx, dy] = instruction["offset"]

          known[name] = [x + dx, y + dy]

          del unknown[name]
          progressed = True

        else:
          unknown_keys.append(name)
      else:
        if instruction["a"] in known and instruction["b"] in known:
          [ax, ay] = known[instruction["a"]]
          [bx, by] = known[instruction["b"]]

          dx = int((bx - ax) / 2)
          dy = int((by - ay) / 2)

          known[name] = [ax + dx, ay + dy]

          del unknown[name]
          progressed = True
        else:
          unknown_keys.append(name)
    if not progressed:
      break

  return f"{','.join(str(c) for c in known['SHOVEL'])}"


# -----------------------------------------------


# PART 2 ----------------------------------------
def part_2() -> int:
  return 0


# -----------------------------------------------
