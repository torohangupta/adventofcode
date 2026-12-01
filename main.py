# IMPORTS ---------------------------------------
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

from lib.ansi import ansi
from lib.init_puzzle import init_puzzle
from lib.load_env import load_env
from lib.watch_puzzles import watch

# -----------------------------------------------

# BASE/STARTUP/INITS ----------------------------
sys.stdout.write("\033[2J")
sys.stdout.flush()

load_env()
# -----------------------------------------------


def new_puzzle() -> None:
  date_est = datetime.now(ZoneInfo("America/New_York"))

  day_select = input(
    f"Would you like to start today's ({date_est.strftime('%m/%d/%y')}) puzzle? {ansi.dim('(y/n, or enter to continue)')}: "
  )

  if day_select == "" or day_select == "y":
    # specific day not selected
    if date_est.month != 12:
      return print(ansi.red("Error: Advent of Code is only available in December!"))

  else:
    # get puzzle date
    print("Please input the day & year of the puzzle you want:")
    d = int(input("D: "))
    y = int(input("Y: "))

    init_response = init_puzzle(y, d)
    print(init_response)


def startup() -> None:
  start_select = input(
    f"🛷 🦌 🔔 🎁 ⛄ 🤶 🎅 🎄 {ansi.green('Welcome!')} 🎄 🎅 🤶 ⛄ 🎁 🔔 🦌 🛷"
    "\n\nWould you like to start on a new puzzle or continue with an existing one?"
    f"\n   {ansi.dim('[y] to create new, [enter] to continue working')}: "
  )

  if start_select == "y":
    new_puzzle()
  watch()


startup()
