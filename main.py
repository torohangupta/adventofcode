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


red_green_underline = (ansi.red("~") + ansi.green("~"))*30
# -----------------------------------------------


def new_puzzle() -> str:
  date_est = datetime.now(ZoneInfo("America/New_York"))

  day_select = input(
    f"\n{red_green_underline}\n"
    f"\n\nWould you like to...\n      {ansi.dim('[y]')} Start today's puzzle ({ansi.blue(date_est.strftime('%m/%d/%y'))})\n  {ansi.dim('[enter]')} Start an older puzzle"
        f"\n\n{ansi.dim('[y] to create new, [enter] to continue working')}: "
    # f"Would you like to start today's ({date_est.strftime('%m/%d/%y')}) puzzle?\n{ansi.dim('(y/n, or enter to continue)')}: "
  )

  if day_select == "" or day_select == "y":
    # specific day not selected
    if date_est.month != 12:
      return ansi.red("Error: Advent of Code is only available in December!")
    else:
      return init_puzzle(date_est.year, date_est.day)

  else:
    # get puzzle date
    print("Please input the day & year of the puzzle you want:")
    d = int(input("D: "))
    y = int(input("Y: "))

    return init_puzzle(y, d)


def startup() -> None:
  start_select = input(
    f"🛷 🦌 🔔 🎁 ⛄ 🤶 🎅 🎄   {ansi.green('Welcome!')}   🎄 🎅 🤶 ⛄ 🎁 🔔 🦌 🛷"
    f"\n{red_green_underline}"
    f"\n\nWould you like to...\n      {ansi.dim('[y]')} Start on a new puzzle\n  {ansi.dim('[enter]')} Continue working on an existing puzzle"
    f"\n\n{ansi.dim('[y] to create new, [enter] to continue working')}: "
  )

  if start_select == "y":
    response = new_puzzle()
    print(f"\n{red_green_underline}\n\n\n{response}\n\n{red_green_underline}")
    # a = input("bring watching?")
    # watch()


startup()
