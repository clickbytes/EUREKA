"""Run all R272 checks, then the reviewer's script."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for name in ("F01", "F02", "F03", "F04", "F05"):
    r = subprocess.run([sys.executable, str(HERE / f"{name}.py")], capture_output=True, text=True, timeout=60)
    if r.returncode or f"PASS {name}" not in r.stdout:
        sys.exit(f"FAIL {name}\n{r.stdout}{r.stderr}")
r = subprocess.run([sys.executable, str(HERE / "review_independent.py")], capture_output=True, text=True, timeout=60)
if r.returncode or "PASS R272 review" not in r.stdout:
    sys.exit(f"FAIL review\n{r.stdout}{r.stderr}")
print("PASS R272")
