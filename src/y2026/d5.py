# Advent of Code - 5 December 2026
# -----------------------------------------------
# Puzzle | https://adventofcode.com/2026/day/5
# Input  | https://adventofcode.com/2026/day/5/input
# -----------------------------------------------

# IMPORTS ---------------------------------------
import re
from pathlib import Path

# -----------------------------------------------

# INITS / PUZZLE SCOPED VARS --------------------
input = Path("./bin/y2026/input_d5.txt").read_text(encoding="utf-8").strip().split(" ")


def bksp(arg: int) -> int:
  cast_arg = str(arg)
  arg_len = len(cast_arg)
  if arg_len == 1:
    return -1
  return int(cast_arg[: arg_len - 1])


def oct(arg: int) -> int:
  return int(format(arg, "o"))


def arrow(arg: int, operation: str) -> int:
  """arg is current number"""
  [a, b] = re.findall("\\d", operation)
  output = ""
  for char in str(arg):
    if char == a:
      output += b
    else:
      output += char
  return int(output)


def number(arg: int, operation: str) -> int:
  num = int(re.findall("\\d", operation)[0])

  if arg == 0:
    return num
  else:
    output = str(arg) + str(num)
    return int(output)


def multiply(arg: int, operation: str) -> int:
  divisor = int(re.findall("\\d", operation)[0])
  return arg * divisor


def divide(arg: int, operation: str) -> int:
  divisor = int(re.findall("\\d", operation)[0])
  return arg // divisor


def calculate(operation_arr: list) -> int | None:
  output = 0
  for _, operation in enumerate(operation_arr):
    if "oct" in operation:
      output = oct(output)
    elif "bksp" in operation:
      if bksp(output) == -1:
        return
      else:
        output = bksp(output)
    elif ">" in operation:
      output = arrow(output, operation)
    elif "*" in operation:
      output = multiply(output, operation)
    elif "/" in operation:
      output = divide(output, operation)
    else:
      output = number(output, operation)

  return output


def newcalc(current: int, operation: str) -> int | None:
  if "oct" in operation:
    output = oct(current)
  elif "bksp" in operation:
    if bksp(current) == -1:
      return
    else:
      output = bksp(current)
  elif ">" in operation:
    output = arrow(current, operation)
  elif "*" in operation:
    output = multiply(current, operation)
  elif "/" in operation:
    output = divide(current, operation)
  else:
    output = number(current, operation)

  return output


# -----------------------------------------------


# PART 1 ----------------------------------------
def part_1() -> int:

  answer_object = {}

  for _, o1 in enumerate(input):
    result = calculate([o1])
    if result not in answer_object and result != None:
      answer_object[result] = o1

    for _, o2 in enumerate(input):
      result = calculate([o1, o2])
      if result not in answer_object and result != None:
        answer_object[result] = f"{o1} {o2}"

      for _, o3 in enumerate(input):
        result = calculate([o1, o2, o3])
        if result not in answer_object and result != None:
          answer_object[result] = f"{o1} {o2} {o3}"

  return sum(answer_object.keys())


# -----------------------------------------------


# PART 2 ----------------------------------------
def part_2() -> int:

  visited = set()
  queue = {0}

  while queue:
    current = queue.pop()
    for _, v in enumerate(input):
      result = newcalc(current, v)

      if result not in visited and result != None and len(str(result)) < 5:
        visited.add(result)
        queue.add(result)

  return sum(visited)


# -----------------------------------------------
