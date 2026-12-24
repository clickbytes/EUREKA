"""Run all R281 checks, then the reviewer's script."""
import runpy
from pathlib import Path

for i in range(1, 6):
    runpy.run_path(str(Path(__file__).parent / f"F0{i}.py"), run_name="__main__")
runpy.run_path(str(Path(__file__).parent / "review_independent.py"), run_name="__main__")
print("PASS R281")
