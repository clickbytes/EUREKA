import json
import pathlib
import subprocess

root = pathlib.Path(__file__).resolve().parents[2]
raw = subprocess.run(['git', '-C', str(root), 'show', 'a276b31:reconstruction/premises.json'],
                     check=True, capture_output=True, text=True).stdout
keys = set(json.loads(raw)['premises'])
used = {'ACT', 'HOM', 'CLS', 'LIN', 'BOO', 'FIN', 'EGN', 'AEQ', 'IRR', 'MCV'}
new = {'UNI', 'NPM', 'NAB', 'KMR'}
assert used <= keys
assert not (new & keys)
assert 'MMR' not in keys and 'UNF' in keys   # controls on the snapshot
assert len(new) == 4
assert {'WAV', 'TRA'} <= keys   # near entries discussed in the note
print('F04 ok, ledger entries at a276b31:', len(keys))
