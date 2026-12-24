import pathlib, subprocess, sys
here = pathlib.Path(__file__).resolve().parent
for i in range(1, 6):
    subprocess.run([sys.executable, str(here / f"F0{i}.py")], check=True)
subprocess.run([sys.executable, str(here / "review_independent.py")], check=True)
print("PASS R264: F01-F05 and review checks")
