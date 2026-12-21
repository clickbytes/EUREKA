"""P049 registry and R96 evidence entry point."""
import json
from pathlib import Path
import subprocess
import sys

root=Path(__file__).resolve().parents[2]
reg=json.loads(Path(__file__).with_name("registry.json").read_text())
assert reg["paper"]=="P049"
assert [e["id"] for e in reg["equations"]]==[f"F0{i}" for i in range(1,6)]
assert all(e["check"]=="R96" for e in reg["equations"])
subprocess.run([sys.executable,root/"experiments/R96/check.py"],cwd=root,check=True)
print("PASS P049 registry and evidence wrapper")
