import json
import pathlib

d = json.loads((pathlib.Path(__file__).resolve().parent / 'ledger-snapshot.json').read_text())
laws, prem = d['laws'], d['premises']
union = {k for law in laws.values() for k, v in law['verdicts'].items() if v[0] != 'REDUNDANT'}
assert len(union) == 309
for key in ('RAY', 'LGT', 'PHA', 'EGN', 'PHN', 'DIM'):
    assert key in union
assert 'EIK' not in prem and 'TLC' not in prem
assert 'FRE' not in prem
assert len(union | {'EIK', 'FRE'}) == 311
assert laws['FR10']['verdicts']['COS'][0] == 'NEEDED'
users = lambda k: [c for c, law in laws.items() if k in law['verdicts']]
assert users('PHN') == ['FR10']
assert 'EGN' not in laws['FR10']['verdicts']
assert users('EGN') == ['FR47', 'FR55', 'FR57']
swapped = {k for c, law in laws.items() for k, v in law['verdicts'].items()
           if v[0] != 'REDUNDANT' and not (c == 'FR10' and k == 'PHN')} | {'TLC'}
assert len(swapped) == len(union)
print('PASS F04')
