"""Run all five P036 formula-target evidence controls for R83."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = (
    "experiments/R83/field_trace_check.py",       # T01–T02
    "experiments/R83/trace_controls_check.py",     # T03–T04
    "experiments/R83/potential_check.py",          # T05
)


def main():
    failed = False
    for script in SCRIPTS:
        proc = subprocess.run([sys.executable, str(ROOT / script)], cwd=ROOT, text=True, capture_output=True)
        print(f"$ {sys.executable} {script}\n{proc.stdout}", end="")
        if proc.stderr:
            print(proc.stderr, file=sys.stderr, end="")
        print(f"exit={proc.returncode}")
        failed |= proc.returncode != 0
    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()
