class ansi:
  RESET = "\033[0m"

  # Styles
  BOLD = "\033[1m"
  DIM = "\033[2m"
  UNDERLINE = "\033[4m"

  # Standard (normal/darker) foreground colors
  BLACK = "\033[30m"
  RED = "\033[31m"
  GREEN = "\033[32m"
  YELLOW = "\033[33m"
  BLUE = "\033[34m"
  MAGENTA = "\033[35m"
  CYAN = "\033[36m"
  WHITE = "\033[37m"

  # Grayscale foreground colors (256-color + standard mapping)
  DARK_GRAY = "\033[38;5;240m"
  DARK_GREY = DARK_GRAY
  GRAY = "\033[90m"
  GREY = GRAY
  LIGHT_GRAY = "\033[38;5;250m"
  LIGHT_GREY = LIGHT_GRAY

  # Explicit dark/dim foreground aliases (standard 30-37)
  DARK_BLACK = BLACK
  DARK_RED = RED
  DARK_GREEN = GREEN
  DARK_YELLOW = YELLOW
  DARK_BLUE = BLUE
  DARK_MAGENTA = MAGENTA
  DARK_CYAN = CYAN
  DARK_WHITE = WHITE

  # Bright foreground colors (90-97)
  BRIGHT_BLACK = "\033[90m"
  BRIGHT_RED = "\033[91m"
  BRIGHT_GREEN = "\033[92m"
  BRIGHT_YELLOW = "\033[93m"
  BRIGHT_BLUE = "\033[94m"
  BRIGHT_MAGENTA = "\033[95m"
  BRIGHT_CYAN = "\033[96m"
  BRIGHT_WHITE = "\033[97m"

  @staticmethod
  def style(msg: str, *codes: str) -> str:
    prefix = "".join(codes)
    return f"{prefix}{msg}{ansi.RESET}" if prefix else msg

  @staticmethod
  def bold(msg: str) -> str:
    return f"{ansi.BOLD}{msg}{ansi.RESET}"

  @staticmethod
  def dim(msg: str) -> str:
    return f"{ansi.DIM}{msg}{ansi.RESET}"

  @staticmethod
  def underline(msg: str) -> str:
    return f"{ansi.UNDERLINE}{msg}{ansi.RESET}"

  @staticmethod
  def black(msg: str) -> str:
    return f"{ansi.BLACK}{msg}{ansi.RESET}"

  @staticmethod
  def red(msg: str) -> str:
    return f"{ansi.RED}{msg}{ansi.RESET}"

  @staticmethod
  def green(msg: str) -> str:
    return f"{ansi.GREEN}{msg}{ansi.RESET}"

  @staticmethod
  def yellow(msg: str) -> str:
    return f"{ansi.YELLOW}{msg}{ansi.RESET}"

  @staticmethod
  def blue(msg: str) -> str:
    return f"{ansi.BLUE}{msg}{ansi.RESET}"

  @staticmethod
  def magenta(msg: str) -> str:
    return f"{ansi.MAGENTA}{msg}{ansi.RESET}"

  @staticmethod
  def cyan(msg: str) -> str:
    return f"{ansi.CYAN}{msg}{ansi.RESET}"

  @staticmethod
  def white(msg: str) -> str:
    return f"{ansi.WHITE}{msg}{ansi.RESET}"

  @staticmethod
  def gray(msg: str) -> str:
    return f"{ansi.GRAY}{msg}{ansi.RESET}"

  @staticmethod
  def grey(msg: str) -> str:
    return f"{ansi.GREY}{msg}{ansi.RESET}"

  @staticmethod
  def dark_gray(msg: str) -> str:
    return f"{ansi.DARK_GRAY}{msg}{ansi.RESET}"

  @staticmethod
  def dark_grey(msg: str) -> str:
    return f"{ansi.DARK_GREY}{msg}{ansi.RESET}"

  @staticmethod
  def light_gray(msg: str) -> str:
    return f"{ansi.LIGHT_GRAY}{msg}{ansi.RESET}"

  @staticmethod
  def light_grey(msg: str) -> str:
    return f"{ansi.LIGHT_GREY}{msg}{ansi.RESET}"

  @staticmethod
  def dark_black(msg: str) -> str:
    return f"{ansi.DARK_BLACK}{msg}{ansi.RESET}"

  @staticmethod
  def dark_red(msg: str) -> str:
    return f"{ansi.DARK_RED}{msg}{ansi.RESET}"

  @staticmethod
  def dark_green(msg: str) -> str:
    return f"{ansi.DARK_GREEN}{msg}{ansi.RESET}"

  @staticmethod
  def dark_yellow(msg: str) -> str:
    return f"{ansi.DARK_YELLOW}{msg}{ansi.RESET}"

  @staticmethod
  def dark_blue(msg: str) -> str:
    return f"{ansi.DARK_BLUE}{msg}{ansi.RESET}"

  @staticmethod
  def dark_magenta(msg: str) -> str:
    return f"{ansi.DARK_MAGENTA}{msg}{ansi.RESET}"

  @staticmethod
  def dark_cyan(msg: str) -> str:
    return f"{ansi.DARK_CYAN}{msg}{ansi.RESET}"

  @staticmethod
  def dark_white(msg: str) -> str:
    return f"{ansi.DARK_WHITE}{msg}{ansi.RESET}"

  @staticmethod
  def bright_black(msg: str) -> str:
    return f"{ansi.BRIGHT_BLACK}{msg}{ansi.RESET}"

  @staticmethod
  def bright_red(msg: str) -> str:
    return f"{ansi.BRIGHT_RED}{msg}{ansi.RESET}"

  @staticmethod
  def bright_green(msg: str) -> str:
    return f"{ansi.BRIGHT_GREEN}{msg}{ansi.RESET}"

  @staticmethod
  def bright_yellow(msg: str) -> str:
    return f"{ansi.BRIGHT_YELLOW}{msg}{ansi.RESET}"

  @staticmethod
  def bright_blue(msg: str) -> str:
    return f"{ansi.BRIGHT_BLUE}{msg}{ansi.RESET}"

  @staticmethod
  def bright_magenta(msg: str) -> str:
    return f"{ansi.BRIGHT_MAGENTA}{msg}{ansi.RESET}"

  @staticmethod
  def bright_cyan(msg: str) -> str:
    return f"{ansi.BRIGHT_CYAN}{msg}{ansi.RESET}"

  @staticmethod
  def bright_white(msg: str) -> str:
    return f"{ansi.BRIGHT_WHITE}{msg}{ansi.RESET}"