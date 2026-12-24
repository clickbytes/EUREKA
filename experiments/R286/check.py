"""Run all R286 checks."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for name in ("F01", "F02", "F03", "F04", "F05"):
    r = subprocess.run([sys.executable, str(HERE / f"{name}.py")],
                       capture_output=True, text=True, timeout=60)
    if r.returncode or f"PASS {name}" not in r.stdout:
        sys.exit(f"FAIL {name}\n{r.stdout}{r.stderr}")
r = subprocess.run([sys.executable, str(HERE / "review_independent.py")],
                   capture_output=True, text=True, timeout=60)
if r.returncode or "PASS R286 independent review checks" not in r.stdout:
    sys.exit(f"FAIL review_independent\n{r.stdout}{r.stderr}")
print("PASS R286 F01-F05 and review checks")
