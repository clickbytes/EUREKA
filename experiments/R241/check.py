"""Replay all R241 exact checks."""
import pathlib
import subprocess
import sys

here = pathlib.Path(__file__).resolve().parent
for i in range(1, 6):
    subprocess.run([sys.executable, str(here / f'F0{i}.py')], check=True)
subprocess.run([sys.executable, str(here / 'review_independent.py')], check=True)
print('PASS R241 F01-F05 and review check')
