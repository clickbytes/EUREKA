#!/usr/bin/env python
"""R273/F05: the ledger table covers exactly the 44 open verdicts of the snapshot."""
import json, pathlib, re

here = pathlib.Path(__file__).resolve().parent
led = json.loads((here / 'ledger-snapshot.json').read_text())
open_ = {(c, k) for c, law in led['laws'].items() for k, v in law['verdicts'].items() if v[0] == 'UNRESOLVED'}
assert len(open_) == 44

def rows(path):
    pat = re.compile(r'^\| (FR\d\d) \| (\w+) \| UNRESOLVED \| (\w+) \|', re.M)
    return pat.findall(path.read_text())

table = rows(here / 'F05.md')
assert len(table) == 44 and {(c, k) for c, k, _ in table} == open_
count = {n: sum(v == n for _, _, v in table) for n in ('NEEDED', 'REDUNDANT', 'UNRESOLVED')}
assert count == {'NEEDED': 3, 'REDUNDANT': 9, 'UNRESOLVED': 32}, count
assert rows(here.parents[1] / 'reconstruction' / 'OPEN-VERDICTS.md') == table   # same verdicts on the reader page
assert ('FR01', 'BOO') not in open_            # control: a settled entry is not in the set
print('PASS R273/F05', count)
