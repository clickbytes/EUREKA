"""R291 replay."""
import pathlib, subprocess, sys
here = pathlib.Path(__file__).resolve().parent
for name in [f"F0{i}.py" for i in range(1, 6)] + ["review_independent.py"]:
    subprocess.run([sys.executable, str(here / name)], check=True)
print("PASS R291")
