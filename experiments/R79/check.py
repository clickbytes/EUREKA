#!/usr/bin/env python3
"""Run the frozen R79 numerical controls in order."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = (
    "experiments/R79/radial_check.py",
    "experiments/R79/scale_check.py",
    "experiments/R79/lensing_check.py",
)
for script in SCRIPTS:
    print(f"$ .venv/bin/python {script}", flush=True)
    result = subprocess.run(
        [sys.executable, str(ROOT / script)],
        cwd=ROOT,
        text=True,
        capture_output=True,
    )
    if result.stdout:
        print(result.stdout, end="" if result.stdout.endswith("\n") else "\n")
    if result.stderr:
        print(result.stderr, file=sys.stderr, end="" if result.stderr.endswith("\n") else "\n")
    print(f"exit code: {result.returncode}", flush=True)
    if result.returncode:
        raise SystemExit(result.returncode)
print("R79 controls: PASS")
