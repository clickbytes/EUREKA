#!/usr/bin/env python
"""R275/F04: ledger verdicts at the frozen commit, and why the replacements do not close."""
import json
import subprocess
from pathlib import Path
from sympy import symbols, diag, zeros, Matrix

root = Path(__file__).resolve().parents[2]
frozen = {'FR01': 'UNRESOLVED', 'FR04': 'NEEDED', 'FR06': 'UNRESOLVED', 'FR09': 'REDUNDANT',
          'FR17': 'UNRESOLVED', 'FR24': 'UNRESOLVED', 'FR39': 'REDUNDANT', 'FR44': 'UNRESOLVED',
          'FR45': 'REDUNDANT', 'FR48': 'UNRESOLVED', 'FR50': 'UNRESOLVED'}
# read the ledger as it was when the plan was frozen, so later edits do not move the check
text = subprocess.check_output(['git', '-C', str(root), 'show', 'dd8d213:reconstruction/premises.json'])
laws = json.loads(text)['laws']
have = {k: v['verdicts']['ACT'][0] for k, v in laws.items() if 'ACT' in v.get('verdicts', {})}
assert have == frozen and len(frozen) == 11

# FR04: two positive conserved norms, two energies, both "the generator"
w1, w2 = symbols('w1 w2', positive=True)
G = diag(w1, w2)
for M in (diag(1, 1), G**2):
    assert G.T * M - M * G == zeros(2)
c1, c2 = symbols('c1 c2', real=True)
c = Matrix([c1, c2])
J = [c1**2, c2**2]
Jp = [w1**2 * c1**2, w2**2 * c2**2]
assert (c.T * G**2 * G * c)[0] == w1 * Jp[0] + w2 * Jp[1]          # E' = J' omega
assert (c.T * G**2 * G * c)[0] != w1 * J[0] + w2 * J[1]            # not J omega with the old norm

# FR39: the uniform mode theta'' = 0 keeps no positive quadratic form
A = Matrix([[0, 1], [0, 0]])
a, b, d = symbols('a b d', real=True)
M = Matrix([[a, b], [b, d]])
eq = A.T * M + M * A
assert eq == Matrix([[0, a], [a, 2 * b]])      # forces a = 0, so M is not positive
print('PASS F04')
