"""R276/F04: ledger facts used by the price table."""
import json
import subprocess
from pathlib import Path

L = json.loads(subprocess.check_output(['git', '-C', str(Path(__file__).resolve().parents[2]), 'show', 'dd8d213:reconstruction/premises.json']))
P, laws = L['premises'], L['laws']
assert P['CON']['origin'] == P['SEP']['origin'] == P['FIN']['origin'] == P['CLS']['origin'] == 'new'
assert P['EAF']['origin'] == 'imported'
assert 'with energy and momentum as its conserved charges' in P['ACT']['text']
assert not {'SFM', 'SFV', 'LTN', 'NFI', 'EFB', 'IDB', 'NCE', 'TWB', 'PLY', 'TMP', 'CTE', 'DFE'} & set(P)
use = {k: laws[k]['verdicts']['CON'][0] for k in laws if 'CON' in laws[k]['verdicts'] and k != 'FR53'}
want = {'FR01': 'NEEDED', 'FR04': 'NEEDED', 'FR07': 'NEEDED', 'FR08': 'NEEDED', 'FR09': 'REDUNDANT', 'FR44': 'REDUNDANT'}
assert use == want, use
assert laws['FR28']['verdicts']['EAF'][0] == 'NEEDED'
direct = {k: set(laws[k]['verdicts']) for k in ('FR01', 'FR04', 'FR07', 'FR08')}
assert direct['FR01'] & {'EAF', 'SEP', 'CLS'} == {'CLS'}
assert not (direct['FR04'] | direct['FR07'] | direct['FR08']) & {'EAF', 'SEP', 'CLS'}
assert laws['FR01']['verdicts']['ACT'][0] == 'UNRESOLVED'
# the trade adds entries: EAF, SFM, SEP for FR01
assert len({'EAF', 'SFM', 'SEP', 'CLS'} - direct['FR01']) == 3
assert len({'EAF', 'SFM', 'SEP', 'CLS'} - direct['FR04']) == 4
assert 'REL' in direct['FR04'] and laws['FR04']['verdicts']['REL'][0] == 'REDUNDANT'
assert len({'EAF', 'SEP'} - direct['FR01']) == 2 and len({'EAF', 'SEP', 'CLS'} - direct['FR04']) == 3
print('PASS F04')
