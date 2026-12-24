"""Run the five exact checks of R277 and the review's independent checks."""
import pathlib
import subprocess
import sys

here = pathlib.Path(__file__).resolve().parent
for name in ("F01", "F02", "F03", "F04", "F05", "review_independent"):
    subprocess.run([sys.executable, str(here / (name + ".py"))], check=True, timeout=60)
print("PASS R277: five checks and the review checks")
