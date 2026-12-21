"""Run exact R96 moment, tensor and sensor controls."""
from pathlib import Path
import subprocess
import sys

root=Path(__file__).resolve().parents[2]
for name in ("sharp_check.py","feasibility_check.py","tensor_check.py","higher_check.py"):
    script=Path(__file__).with_name(name)
    print("RUN",script.relative_to(root))
    subprocess.run([sys.executable,str(script)],cwd=root,check=True)
print("PASS R96 T01-T05 evidence checks")
