import inspect
import json
import sys
import time
import traceback
from collections.abc import Callable
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from lib.ansi import ansi

InputLoader = Callable[[Path], str]
TimingsStore = dict[str, dict[str, float]]


def clear_screen() -> None:
  if sys.stdout.isatty():
    print("\033[2J", end="", flush=True)


def run_ms(fn: Callable[..., object], *args: object) -> tuple[object, float]:
  start = time.perf_counter()
  result = fn(*args)
  elapsed_ms = (time.perf_counter() - start) * 1_000
  return result, elapsed_ms


def load_timings(timings_path: Path) -> TimingsStore:
  if not timings_path.exists():
    return {}
  try:
    data = json.loads(timings_path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
      return {
        str(k): {str(fn): float(ms) for fn, ms in v.items()}
        for k, v in data.items()
        if isinstance(v, dict)
      }
  except (OSError, ValueError, TypeError):
    pass
  return {}


def save_timings(timings_path: Path, timings: TimingsStore) -> None:
  try:
    timings_path.parent.mkdir(parents=True, exist_ok=True)
    timings_path.write_text(json.dumps(timings, indent=2) + "\n", encoding="utf-8")
  except OSError as exc:
    print(f"{ansi.yellow('Warning: could not save timings')}: {exc}")


def format_delta(current_ms: float, prev_ms: float | None) -> str:
  if prev_ms is None:
    return str(ansi.dim("(new)"))

  diff = current_ms - prev_ms
  if abs(diff) < 0.001:
    return str(ansi.dim("(+0.000 ms)"))
  if diff < 0:
    return str(ansi.green(f"({diff:+.3f} ms)"))
  return str(ansi.red(f"({diff:+.3f} ms)"))


def format_traceback(
  exc: BaseException,
  limit: int = 3,
  root_dir: Path | None = None,
) -> str:
  tb = exc.__traceback__
  if tb is None:
    return f"{type(exc).__name__}: {exc}"

  frames = traceback.extract_tb(tb)
  if not frames:
    return f"{type(exc).__name__}: {exc}"

  selected = frames[-limit:] if limit > 0 else frames
  root = root_dir.resolve() if root_dir is not None else None

  lines: list[str] = []
  for frame in selected:
    path_str = frame.filename
    if root is not None:
      try:
        path_str = str(Path(frame.filename).resolve().relative_to(root))
      except ValueError:
        pass
    code = (frame.line or "").strip()
    lines.append(f"  {path_str}:{frame.lineno} in {frame.name} -> {code}")

  lines.append(f"  {type(exc).__name__}: {exc}")
  return "\n".join(lines)


def load_module(py_file: Path, src_dir: Path):
  rel = py_file.relative_to(src_dir).with_suffix("")
  mod_name = "aoc_watch_" + "_".join(rel.parts)
  spec = spec_from_file_location(mod_name, py_file)
  if spec is None or spec.loader is None:
    raise ImportError(f"Could not load spec for {py_file}")
  module = module_from_spec(spec)
  spec.loader.exec_module(module)
  return module


def accepts_input(fn: Callable[..., object]) -> bool:
  try:
    sig = inspect.signature(fn)
  except (TypeError, ValueError):
    return False

  for param in sig.parameters.values():
    if param.kind in (
      inspect.Parameter.POSITIONAL_ONLY,
      inspect.Parameter.POSITIONAL_OR_KEYWORD,
      inspect.Parameter.VAR_POSITIONAL,
    ):
      return True
  return False


def snapshot(src_dir: Path) -> dict[Path, int]:
  if not src_dir.exists():
    return {}
  result: dict[Path, int] = {}
  try:
    for p in src_dir.rglob("*.py"):
      if p.name == "__init__.py" or "__pycache__" in p.parts:
        continue
      try:
        result[p] = p.stat().st_mtime_ns
      except OSError:
        continue
  except OSError:
    return result
  return result


def latest_file(snap: dict[Path, int], src_dir: Path) -> Path | None:
  files = snap if snap else snapshot(src_dir)
  if not files:
    return None
  return max(files.items(), key=lambda item: item[1])[0]


def run_file(
  py_file: Path,
  root_dir: Path | None = None,
  src_dir: Path | None = None,
  timings_path: Path | None = None,
  input_loader: InputLoader | None = None,
) -> None:
  clear_screen()

  root = (root_dir or Path.cwd()).resolve()
  src = (src_dir or (root / "src")).resolve()
  timings_file = (timings_path or (root / "bin" / "timings.json")).resolve()

  try:
    label = str(py_file.relative_to(root))
  except ValueError:
    label = str(py_file)

  try:
    module = load_module(py_file, src)
  except Exception as exc:  # noqa: BLE001
    print(f"[{ansi.cyan(label)}] {ansi.red('Import/load error')}: {exc}")
    return

  data = ""
  if input_loader is not None:
    try:
      data = input_loader(py_file)
    except Exception as exc:  # noqa: BLE001
      print(f"[{ansi.cyan(label)}] {ansi.red('Input loader error')}: {exc}")
      data = ""

  timings = load_timings(timings_file)
  file_timings = timings.setdefault(label, {})
  updated = False

  for fn_name in ("part_1", "part_2"):
    fn = getattr(module, fn_name, None)
    if not callable(fn):
      continue

    try:
      if accepts_input(fn):
        out, ms = run_ms(fn, data)
      else:
        out, ms = run_ms(fn)
    except Exception as exc:  # noqa: BLE001
      print(
        f"[{ansi.cyan(label)}] {fn_name} {ansi.red('failed')}\n {ansi.dim(str(exc))}\n{ansi.dim(format_traceback(exc))}\n\n"
      )
      continue

    prev_ms = file_timings.get(fn_name)
    delta_str = format_delta(ms, prev_ms)
    file_timings[fn_name] = round(ms, 4)
    updated = True

    print(
      f"[{ansi.cyan(label)}] {fn_name}: {ansi.bold(repr(out))} "
      f"({ms:.3f} ms) {delta_str}\n"
    )

  if updated:
    save_timings(timings_file, timings)


def watch(
  poll_interval: float = 0.25,
  input_loader: InputLoader | None = None,
  timings_path: Path | None = None,
) -> None:
  root = Path.cwd().resolve()
  src = root / "src"
  timings_file = timings_path or (root / "bin" / "timings.json")
  seen = snapshot(src)
  latest = latest_file(seen, src)

  if latest is not None:
    try:
      run_file(latest, root, src, timings_file, input_loader)
    except Exception as exc:  # noqa: BLE001
      print(f"{ansi.red('Run error')}: {exc}")
  else:
    clear_screen()

  print(
    ansi.dim(f"Watching {src.relative_to(root)}/ for latest edit (Ctrl+C to stop)...")
  )

  try:
    while True:
      time.sleep(poll_interval)
      try:
        current = snapshot(src)
        changed = [
          (path, mtime) for path, mtime in current.items() if seen.get(path) != mtime
        ]
        if changed:
          newest_path, _ = max(changed, key=lambda item: item[1])
          run_file(newest_path, root, src, timings_file, input_loader)
          print(
            ansi.dim(
              f"Watching {src.relative_to(root)}/ for latest edit (Ctrl+C to stop)..."
            )
          )
        seen = current
      except Exception as exc:  # noqa: BLE001
        print(f"{ansi.red('Watcher error')}: {exc}")
  except KeyboardInterrupt:
    print(f"\n{ansi.yellow('Stopped watching.')}")
