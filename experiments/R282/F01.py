"""F01: the 22 entries of the snapshot are the group of R272 (model M3) and each has a statement."""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from models import ENTRIES, KEYS, STATEMENTS  # noqa: E402

spec = importlib.util.spec_from_file_location("r272", HERE.parent / "R272" / "models.py")
r272 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r272)

assert len(KEYS) == 22 and set(KEYS) == r272.held("M3")
assert set(STATEMENTS) == set(KEYS)
assert all(v["origin"] in ("imported", "new") for v in ENTRIES.values())      # none from STO

# the snapshot equals the premise list at the fixed commit, when git can show it
r = subprocess.run(["git", "-C", str(HERE), "show", "1394edc:reconstruction/premises.json"],
                   capture_output=True, text=True, timeout=30)
if r.returncode == 0:
    old = json.loads(r.stdout)["premises"]
    assert all(old[k] == ENTRIES[k] for k in KEYS)
    source = "compared with commit 1394edc"
else:
    source = "commit not available, snapshot not compared"
assert "XXX" not in KEYS                                                       # control
print(f"PASS F01 22 statements; {source}")
