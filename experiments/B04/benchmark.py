"""Three paired trials on the original B04 workloads, including CLI startup."""
from pathlib import Path
import json
import subprocess
import sys
import time
from statistics import median

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'tools'))
from transform import FAMILIES


def invoke(*args):
    raw = subprocess.check_output([sys.executable,'tools/transform.py',*args],cwd=ROOT)
    return json.loads(raw)


def measure(name):
    keys = [r['key'] for r in FAMILIES[name].RECIPES[:5]]
    answers = None
    samples = []
    for trial in range(3):
        row = {}
        for mode in (['serial','group'] if trial%2 == 0 else ['group','serial']):
            start = time.perf_counter()
            result = (invoke('family', name) if mode=='group'
                      else [invoke('run',key)[0] for key in keys])
            row[mode] = time.perf_counter()-start
            assert [r['key'] for r in result] == keys
            if answers is None:
                answers = result
            assert result == answers, 'changed ordered answers'
        row['ratio'] = row['serial']/row['group']
        print(name, trial+1, json.dumps(row), flush=True)
        samples.append(row)
    for field in ('serial','group','ratio'):
        values = [row[field] for row in samples]
        print(name, field, 'min median max', min(values),median(values),max(values),flush=True)


if __name__ == '__main__':
    for family in ('energy','rates','phase'):
        measure(family)
