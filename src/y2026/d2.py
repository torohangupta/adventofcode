# Advent of Code - 2 December 2026
# -----------------------------------------------
# Puzzle | https://adventofcode.com/2026/day/2
# Input  | https://adventofcode.com/2026/day/2/input
# -----------------------------------------------

# IMPORTS ---------------------------------------
from pathlib import Path

# -----------------------------------------------

# INITS / PUZZLE SCOPED VARS --------------------
input = [*Path("./bin/y2026/input_d2.txt").read_text(encoding="utf-8").strip()]

# pre-processing a distance dictionary
#   i.e.: given a start and end, just use distance[start][end]
distance = {}
# this is repeating, but the base path is "roygbv" - the function below splits it to an array
path = [*"roygbv"]
p_len = len(path)

# pre-compute a dict of start > end distances
for i, start in enumerate(path):
  if start not in distance:
    distance[start] = {}

  for j, end in enumerate(path):
    distance_calc = (j - i + p_len) % 6
    if distance_calc == 0:
      distance_calc = 6
    distance[start][end] = distance_calc
# end distance pre-processing

# -----------------------------------------------


# PART 1 ----------------------------------------
def part_1() -> int:

  # solution calculation
  start = "r"
  travel_distance = 0

  for _, current in enumerate(input):
    travel_distance += distance[start][current]
    start = current

  return travel_distance


# -----------------------------------------------


# PART 2 ----------------------------------------
def part_2() -> int:
  # pre-compute
  freq = {}

  # pre-processing - get the count of all the waypoints
  for _, v in enumerate(input):
    if v not in freq:
      freq[v] = 1
    else:
      freq[v] += 1
  # end pre-processing

  # init the maximum distance path and the index for the lastest waypoint
  max_path = []
  latest_waypt = -1

  # this part is a bit complicated, but the main ideas are in the for loop and the array manipulation after it

  # here, we check the array to ensure that the waypoints in path exist...
  # ... and if they don't - store the index of that missing path, since we'll want to start there
  for i, v in enumerate(path):
    if v in freq:
      max_path.append(v)
    else:
      latest_waypt = i


  # and then to calculate the max path distance by reforming the array to begin at the latest index we can
  # need to reverse because the distance between the given paths in the correct directions are 1, in reverse it's len(path)-1
  # i.e a>b = 1 but b>a = 25
  max_path = (max_path[latest_waypt - 1 :] + max_path[: latest_waypt - 1])[::-1]

  travel_distance = 0
  start = max_path[0]

  # and the calcs!
  for i, v in enumerate(max_path):
    travel_distance += ((freq[v] - 1) * 6) + distance[start][v]
    start = v

  return travel_distance


# -----------------------------------------------
