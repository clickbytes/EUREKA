"""P039 verification entry point; source evidence remains in R86."""
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
registry = json.loads((Path(__file__).with_name("registry.json")).read_text())
assert registry["paper"] == "P039" and len(registry["equations"]) == 5
assert [row["id"] for row in registry["equations"]] == [f"F0{i}" for i in range(1, 6)]
subprocess.run([sys.executable, ROOT / "experiments/R86/check.py"], cwd=ROOT, check=True)
print("PASS P039 registry and evidence wrapper")
