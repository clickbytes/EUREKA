#!/usr/bin/env python
"""Replay all R273 checks."""
import pathlib, subprocess, sys

here = pathlib.Path(__file__).resolve().parent
for name in [f'F0{i}.py' for i in range(1, 6)] + ['review_independent.py']:
    r = subprocess.run([sys.executable, str(here / name)], capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stdout + r.stderr)
print('PASS R273 (F01-F05 and internal review checks)')
