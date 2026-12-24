"""R237/F05 exact checks: the common lemma and the pinned premise ledger."""
import json
from pathlib import Path
import sympy as sp

# Common lemma: with sum q = 0, sum c q = 0 forces constant c iff rank = N - 1
def forced(M):
    assert M*sp.ones(M.cols, 1) == sp.zeros(M.rows, 1)
    return len(M.nullspace()) == 1
good = sp.Matrix([[1, -1, 0], [0, 1, -1]])
assert good.rank() == 2 and forced(good)
bad = sp.Matrix([[1, 1, -2]])          # collinear threshold: rank 1
assert not forced(bad)
assert bad*sp.Matrix([3, 1, 2]) == sp.zeros(1, 1)

# Pinned input of R231 (premises.json at commit 0d718c1); no live shared file is read
snap = Path(__file__).resolve().parents[1]/'R231'/'ledger-snapshot.json'
prem = json.loads(snap.read_text())['premises']
assert len(prem) == 70
for key in ('MET', 'RAT', 'NOF', 'ONE', 'ACT', 'CON', 'LNK', 'LOC', 'MTO', 'NBG'):
    assert key in prem, key
assert 'MIN' not in prem          # minimal coupling had no entry there
for key in ('GI', 'LCP', 'MSL', 'FAC', 'SLF', 'ONF', 'GEN'):
    assert key not in prem, key
print('F05 ok')
