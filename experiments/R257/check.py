"""Run all R257 checks and confirm the snapshot."""
import hashlib
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHA = "6eafb3d2fa3d633c52c5d68534eb98f73dd70a3964eebb621832f1e54a37ef53"
assert hashlib.sha256((HERE / "ledger-snapshot.json").read_bytes()).hexdigest() == SHA, "snapshot changed"
for name in [f"F0{i}.py" for i in range(1, 6)] + ["review_independent.py"]:
    subprocess.run([sys.executable, str(HERE / name)], check=True)
print("PASS R257")
