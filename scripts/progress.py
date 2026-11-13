#!/usr/bin/env python3
"""Progress overview for the learning repo.

    python scripts/progress.py              # Python tests, C++ tests, TODO.md
    python scripts/progress.py --no-cpp     # without C++
    python scripts/progress.py --no-python  # without the Python tests
    python scripts/progress.py --build release   # choose the C++ build directory

Python: runs pytest over ``basics/`` and counts passed/failed/todo per module.
C++:    runs all ``test_*`` programs in ``basics/cpp/build/<preset>/`` (build them first!).
TODO:   counts the ticked checkboxes per section in TODO.md.
"""

from __future__ import annotations

import argparse
import contextlib
import io
import os
import re
import subprocess
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BAR_WIDTH = 24


def bar(done: int, total: int) -> str:
    if total == 0:
        return "·" * BAR_WIDTH
    filled = round(BAR_WIDTH * done / total)
    return "█" * filled + "░" * (BAR_WIDTH - filled)


def pct(done: int, total: int) -> str:
    return f"{100 * done / total:5.1f} %" if total else "   – "


# ---------------------------------------------------------------------------
# Python
# ---------------------------------------------------------------------------
class _Collector:
    """Minimal pytest plugin that collects results per module folder."""

    def __init__(self) -> None:
        self.results: dict[str, dict[str, int]] = defaultdict(
            lambda: {"passed": 0, "failed": 0, "todo": 0, "errors": 0}
        )

    @staticmethod
    def _module(nodeid: str) -> str:
        return Path(nodeid.split("::")[0]).parent.as_posix()

    def pytest_collectreport(self, report) -> None:  # noqa: ANN001
        if report.failed:
            self.results[self._module(report.nodeid or "basics/?")]["errors"] += 1

    def pytest_runtest_logreport(self, report) -> None:  # noqa: ANN001
        mod = self._module(report.nodeid)
        if report.when == "call":
            if report.passed:
                self.results[mod]["passed"] += 1
            elif report.failed:
                self.results[mod]["failed"] += 1
            elif report.skipped:
                self.results[mod]["todo"] += 1
        elif report.when == "setup":
            if report.failed:
                self.results[mod]["failed"] += 1
            elif report.skipped:
                self.results[mod]["todo"] += 1


def python_progress() -> tuple[int, int]:
    try:
        import pytest
    except ImportError:
        print("  pytest is not installed: pip install -r requirements.txt")
        return 0, 0
    collector = _Collector()
    old_cwd = Path.cwd()
    os.chdir(ROOT)
    buffer = io.StringIO()
    try:
        with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(buffer):
            pytest.main(["-q", "-p", "no:cacheprovider", "--continue-on-collection-errors", "basics"],
                        plugins=[collector])
    finally:
        os.chdir(old_cwd)

    track_order = ["python", "math", "cs", "finance"]

    def sort_key(mod: str) -> tuple[int, str]:
        parts = mod.split("/")
        track = parts[1] if len(parts) > 1 else ""
        return (track_order.index(track) if track in track_order else 99, mod)

    total_passed = total_tests = 0
    print(f"  {'Module':<40} {'Progress':<{BAR_WIDTH}}   solved  failed  todo")
    for mod in sorted(collector.results, key=sort_key):
        r = collector.results[mod]
        n = r["passed"] + r["failed"] + r["todo"]
        total_passed += r["passed"]
        total_tests += n
        note = f"   ⚠ {r['errors']} import/syntax error(s)" if r["errors"] else ""
        print(f"  {mod:<40} {bar(r['passed'], n)}  {r['passed']:>4}/{n:<4} {r['failed']:>5} "
              f"{r['todo']:>5}{note}")
    print(f"  {'TOTAL':<40} {bar(total_passed, total_tests)}  {total_passed:>4}/{total_tests:<4}"
          f"  {pct(total_passed, total_tests)}")
    return total_passed, total_tests


# ---------------------------------------------------------------------------
# C++
# ---------------------------------------------------------------------------
SUMMARY_RE = re.compile(r"^(\S+): (\d+) passed, (\d+) failed, (\d+) todo", re.MULTILINE)


def cpp_progress(preset: str) -> tuple[int, int]:
    build_dir = ROOT / "basics" / "cpp" / "build" / preset
    if not build_dir.is_dir():
        print(f"  No build found ({build_dir.relative_to(ROOT)}). Build first:")
        print(f"    cd basics/cpp; cmake --preset {preset}; cmake --build --preset {preset}")
        return 0, 0
    exes = sorted(p for p in build_dir.glob("test_*")
                  if p.is_file() and (p.suffix == ".exe" or os.access(p, os.X_OK)))
    if not exes:
        print("  No test programs found. Did the build run?")
        return 0, 0
    rows: list[tuple[str, str]] = []
    total_passed = total_tests = 0
    for exe in exes:
        try:
            out = subprocess.run([str(exe)], capture_output=True, text=True, timeout=120,
                                 encoding="utf-8", errors="replace").stdout
        except subprocess.TimeoutExpired:
            rows.append((exe.stem, f"  {exe.stem:<40} TIMEOUT (deadlock?)"))
            continue
        match = SUMMARY_RE.search(out)
        if not match:
            rows.append((exe.stem, f"  {exe.stem:<40} no summary (crash?)"))
            continue
        suite = match.group(1)
        passed, failed, todo = (int(match.group(i)) for i in (2, 3, 4))
        n = passed + failed + todo
        total_passed += passed
        total_tests += n
        rows.append((suite, f"  {suite:<40} {bar(passed, n)}  {passed:>4}/{n:<4} {failed:>5} {todo:>5}"))
    print(f"  {'Module':<40} {'Progress':<{BAR_WIDTH}}   solved  failed  todo")
    for _, row in sorted(rows):
        print(row)
    print(f"  {'TOTAL':<40} {bar(total_passed, total_tests)}  {total_passed:>4}/{total_tests:<4}"
          f"  {pct(total_passed, total_tests)}")
    return total_passed, total_tests


# ---------------------------------------------------------------------------
# TODO.md
# ---------------------------------------------------------------------------
CHECKBOX_RE = re.compile(r"^\s*[-*] \[( |x|X)\]")


def todo_progress() -> tuple[int, int]:
    path = ROOT / "TODO.md"
    if not path.exists():
        print("  TODO.md not found")
        return 0, 0
    sections: dict[str, list[int]] = {}
    current = "(no section)"
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            current = line[3:].strip()
            continue
        m = CHECKBOX_RE.match(line)
        if m:
            done_total = sections.setdefault(current, [0, 0])
            done_total[1] += 1
            if m.group(1).lower() == "x":
                done_total[0] += 1
    total_done = sum(v[0] for v in sections.values())
    total = sum(v[1] for v in sections.values())
    for name, (done, n) in sections.items():
        label = name if len(name) <= 40 else name[:37] + "..."
        print(f"  {label:<40} {bar(done, n)}  {done:>4}/{n:<4}")
    print(f"  {'TOTAL':<40} {bar(total_done, total)}  {total_done:>4}/{total:<4}  {pct(total_done, total)}")
    return total_done, total


def main() -> None:
    with contextlib.suppress(AttributeError):
        sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--no-python", action="store_true")
    parser.add_argument("--no-cpp", action="store_true")
    parser.add_argument("--build", default="debug", help="C++ preset/build folder (default: debug)")
    args = parser.parse_args()

    print(f"\nProgress – as of {date.today().isoformat()}\n")
    if not args.no_python:
        print("Python tests (pytest)")
        python_progress()
        print()
    if not args.no_cpp:
        print(f"C++ tests (basics/cpp/build/{args.build})")
        cpp_progress(args.build)
        print()
    print("TODO.md")
    todo_progress()
    print()


if __name__ == "__main__":
    main()
