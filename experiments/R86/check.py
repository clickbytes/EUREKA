"""Run the frozen R86 exact and high precision evidence checks."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
for name in ("spherical_check.py", "transfer_check.py", "coupling_check.py"):
    script = Path(__file__).with_name(name)
    print(f"RUN {script.relative_to(ROOT)}")
    subprocess.run([sys.executable, str(script)], cwd=ROOT, check=True)
print("PASS R86 T01-T05 evidence checks")
