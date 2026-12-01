import os
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from lib.ansi import ansi


def fetch_input(year: int, day: int) -> str:
  session = os.environ.get("AOC_SESSION_COOKIE")
  if not session:
    raise RuntimeError("Missing AOC_SESSION_COOKIE in environment or .env file.")

  url = f"https://adventofcode.com/{year}/day/{day}/input"
  req = Request(
    url,
    headers={
      "Cookie": f"session={session}",
      # Advent of Code asks automated requests to identify contact/repo info
      "User-Agent": "aoc-runner/1.0 (github.com/your-username/advent-of-code)",
    },
  )

  try:
    with urlopen(req, timeout=15) as resp:
      return resp.read().decode("utf-8")
  except HTTPError as exc:
    body = exc.read().decode("utf-8", errors="replace").strip()
    raise RuntimeError(f"HTTP {exc.code} fetching {url}: {body}") from exc


def create_files(year: int, day: int) -> None:

  puzzle_text = f"""# Advent of Code - {day} December {year}
# -----------------------------------------------
# Puzzle | https://adventofcode.com/{year}/day/{day}
# Input  | https://adventofcode.com/{year}/day/{day}/input
# -----------------------------------------------
  
# IMPORTS ---------------------------------------
from pathlib import Path

# -----------------------------------------------

# INITS / PUZZLE SCOPED VARS --------------------
input = Path("./bin/y{year}/input_d{day}.txt").read_text(encoding="utf-8").split("\\n")

# -----------------------------------------------


# PART 1 ----------------------------------------
def part_1() -> int:
  return 0


# -----------------------------------------------


# PART 2 ----------------------------------------
def part_2() -> int:
  return 0


# -----------------------------------------------
"""

  # init paths & fetch input
  puzzle_path = Path(f"src/y{year}/d{day}.py")
  puzzle_input_path = Path(f"bin/y{year}/input_d{day}.txt")

  if puzzle_path.exists():
    raise FileExistsError(f"Refusing to overwrite existing file: {puzzle_path}")

  puzzle_input = fetch_input(year, day)

  # make dirs and write files - input file first so if it doesn't exist, it doens't make the puzzle file
  puzzle_input_path.parent.mkdir(parents=True, exist_ok=True)
  puzzle_input_path.write_text(puzzle_input, encoding="utf-8")

  puzzle_path.parent.mkdir(parents=True, exist_ok=True)
  puzzle_path.write_text(puzzle_text, encoding="utf-8")


def init_puzzle(year: int, day: int) -> str:
  try:
    create_files(year, day)
    return f"Successfully created {ansi.dim(f"./bin/y{year}/input_d{day}.txt")}!\nSuccessfully created {ansi.dim(f"./src/y{year}/d{day}.py")}!"

  except FileExistsError:
    return f"{ansi.yellow('WARNING')}: Files for 12/{day}/{year} already exist!"
  except RuntimeError:
    return f"{ansi.yellow('WARNING')}: There was a problem getting the input files for 12/{day}/{year}. Maybe the puzzle doesn't exist?"
