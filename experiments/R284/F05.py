"""R284 F05: price against the ledger at 1394edc (reads git, never the live file)."""
import json
import pathlib
import subprocess

root = pathlib.Path(__file__).resolve().parents[2]
text = subprocess.run(['git', 'show', '1394edc:reconstruction/premises.json'], cwd=root,
                      check=True, capture_output=True, text=True).stdout
keys = set(json.loads(text)['premises'])
new = {'EQS', 'VMR', 'NJS', 'SST', 'HR1', 'SAM', 'JSS'}
used = {'EGN', 'CHG', 'CHF', 'OPR', 'NZR', 'PRS', 'MCP', 'CON', 'ADE', 'CNT', 'LNK', 'SEP', 'SPC', 'SNG', 'AEQ',
        'UGS', 'TZE', 'DCL', 'SGV', 'CFL', 'ONZ', 'NBO', 'CHS'}
assert not new & keys, new & keys
assert used <= keys, used - keys
removed = set()
assert len(new) - len(removed) == 7
assert 'CPH' not in keys and 'TIM' in keys
assert json.loads(text)['premises']['TIM']['text'].startswith('The material')
print('F05 ok')
