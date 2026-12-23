"""Replay the five reviewed implications and validate the evidence index."""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
for target in range(1, 6):
    subprocess.run([sys.executable, str(Path(__file__).with_name(f'F{target:02d}.py'))], check=True, cwd=ROOT)

ledger = (ROOT / 'FINDINGS/EVIDENCE.md').read_text()
index = (ROOT / 'FINDINGS/REVIEW.md').read_text()
ids = re.findall(r'^- (E-\d{3})\b', ledger, re.M)
rows = re.findall(r'^\| (E-\d{3}) \| ([A-Z_]+) \|', index, re.M)
assert len(ids) == len(set(ids)) and set(ids) == {key for key, _ in rows}
assert len(rows) == len(ids)
assert all(state in {'PROVEN','CONDITIONAL','CONJECTURE','REFUTED','NEEDS_REVIEW'} for _, state in rows)
for path in re.findall(r'\]\(([^)#]+)(?:#[^)]*)?\)', index):
    assert (ROOT / 'FINDINGS' / path).exists(), path
print(f'PASS findings review index: {len(ids)} unique evidence IDs and local links')
