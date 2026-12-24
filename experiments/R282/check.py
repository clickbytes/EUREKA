"""Run all R282 checks, the planted false claim (which must be rejected) and the reviewer's script."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(*args):
    return subprocess.run([sys.executable, str(HERE / args[0]), *args[1:]],
                          capture_output=True, text=True, timeout=60)


for name in ("F01", "F02", "F03", "F04", "F05"):
    r = run(f"{name}.py")
    if r.returncode or f"PASS {name}" not in r.stdout:
        sys.exit(f"FAIL {name}\n{r.stdout}{r.stderr}")
r = run("F03.py", "--plant")
if r.returncode == 0 or "FAIL F03: DATE is not a witness for GRP" not in r.stderr:
    sys.exit("FAIL: the planted false claim of independence was not rejected")
r = run("review_independent.py")
if r.returncode or "PASS R282 review" not in r.stdout:
    sys.exit(f"FAIL review\n{r.stdout}{r.stderr}")
print("PASS R282")
