import copy
import json
import pathlib
import sys

here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[1] / 'tools'))
from premises import base  # noqa: E402  (read-only use of the ledger rule)

d = json.loads((here / 'ledger-snapshot.json').read_text(encoding='utf-8'))


def union(data):
    return set().union(*(base(data, c) for c in data['laws']))


def users(data, key):
    return {c for c in data['laws'] if key in base(data, c)}


u = union(d)
assert len(u) == 275 and {'SPC', 'QNT', 'FLO'} <= u
assert users(d, 'FLO') == {'FR43'}
# FR05 and FR43 inherit SPC and QNT through WAV
for c in ('FR05', 'FR43'):
    assert d['premises']['WAV']['from'] == 'FR04' and {'SPC', 'QNT'} <= base(d, c)
# Ledger reading only (not adopted): the floor redundant through the inherited SPC.
new = copy.deepcopy(d)
new['laws']['FR43']['verdicts']['FLO'][0] = 'REDUNDANT'
new['laws']['FR05']['verdicts']['QNT'][0] = 'REDUNDANT'
v = union(new)
assert u - v == {'FLO'} and len(v) == 274 and {'SPC', 'QNT'} <= v
assert 'EGN' in v and 'MCV' not in d['premises'] and 'MMR' not in d['premises']
assert len(v | {'MCV'}) == 275 and len(v | {'MCV', 'MMR'}) == 276
# Adopted: nothing leaves.
assert len(u | {'MCV'}) == 276 and len(u | {'MCV', 'MMR'}) == 277

# two-level mode: AEQ holds, IRR holds, only two rungs (FR20 needs an endless ladder)
from sympy import Matrix, Rational, I, zeros
Jz = Matrix([[1, 0], [0, -1]])/2
Jm = Matrix([[0, 0], [1, 0]])
Jx, Jy = Matrix([[0, 1], [1, 0]])/2, Matrix([[0, -I], [I, 0]])/2
assert Jz*Jm - Jm*Jz == -Jm                     # amplitude turns at frequency 1
assert I*(Jz*Jx - Jx*Jz) == -Jy
assert I*(Jz*I*(Jz*Jx - Jx*Jz) - I*(Jz*Jx - Jx*Jz)*Jz) == -Jx   # x'' = -x
assert (Jm*Jm) == zeros(2)                       # ladder ends
print('F04 ok')
