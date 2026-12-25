"""Run many jobs, at most 8 at once, each in a fresh interpreter. run({name: job}) -> {name: result}"""
import os, json, subprocess
from concurrent.futures import ThreadPoolExecutor
ROOT = os.environ.get("R498_WORK", "/tmp/r498-work")   # work dir: venv/, run_std/ (a PRyMordial clone), drv/
def run(jobs, tag):
    d = os.path.join(ROOT, "jobs", tag); os.makedirs(d, exist_ok=True)
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", NUMBA_NUM_THREADS="1")
    def one(item):
        name, job = item
        jf, of = os.path.join(d, name + ".json"), os.path.join(d, name + ".out")
        if not (os.path.exists(of) and os.path.exists(jf) and json.load(open(jf)) == job):
            json.dump(job, open(jf, "w"))
            p = subprocess.run([ROOT + "/venv/bin/python", "-B", ROOT + "/drv/bbn.py", jf, of],
                               cwd=ROOT + "/run_std", env=env, capture_output=True, text=True, timeout=600)
            if p.returncode:
                raise RuntimeError(name + "\n" + p.stderr[-3000:])
        return name, json.load(open(of))
    with ThreadPoolExecutor(int(os.environ.get("R498_NPROC", "8"))) as ex:
        return dict(ex.map(one, jobs.items()))
