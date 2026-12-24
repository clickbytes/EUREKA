"""R294/F04: cases using MCP at the fixed commit a276b31."""
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
raw = subprocess.run(["git", "-C", str(ROOT), "show", "a276b31:reconstruction/premises.json"],
                     capture_output=True, text=True, check=True).stdout
d = json.loads(raw)
use = {n: law["verdicts"]["MCP"][0] for n, law in d["laws"].items() if "MCP" in law["verdicts"]}
assert use == {"FR22": "NEEDED", "FR32": "UNRESOLVED", "FR33": "NEEDED",
               "FR50": "NEEDED", "FR60": "NEEDED"}
assert d["premises"]["MCP"]["text"] == "Charge couples to fields in the simplest (minimal) way"
assert not any(x in d["premises"] for x in ("IGP", "ISB", "ANR", "MXS"))
assert "NWT" in d["premises"]  # negative control: an existing key
print("PASS F04")
