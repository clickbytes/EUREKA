"""R279/F04 exact check: names and users in the ledger snapshot of commit 1394edc.

It checks the bookkeeping only. Whether an argument covers a case is a judgement (F04.md).
"""
import json
import pathlib

snap = json.loads((pathlib.Path(__file__).resolve().parent / 'ledger-snapshot.json').read_text())
keys = set(snap['keys'])
assert snap['users'] == {'BLK': ['FR17'], 'CHG': ['FR40'], 'GIT': ['FR17', 'FR44'], 'IDN': ['FR23', 'FR24']}
new = {'SMX', 'POL', 'HE1', 'HE2', 'EXF', 'OCC', 'IRS'}
reused = {'REL', 'FIN', 'ONE', 'CON', 'LNK', 'ONF'}
assert not new & keys, 'a new key collides with the ledger'
assert reused <= keys
print('F04 ok')
