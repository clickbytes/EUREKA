"""R509 runs: R507 jobs with Omega_b h^2 = 0.02230 (1 + f d)^s. usage: R498_WORK=... python3 scan.py"""
import os, sys, json, shutil, subprocess
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); R507 = HERE + "/../R507"
import importlib.util
spec = importlib.util.spec_from_file_location("r507scan", R507 + "/scan.py")
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
from analyze import OMB0, FMAX, FMIN, CONST, QS, SETS
ROOT = S.ROOT; W = ROOT + "/jobs/r509"; os.makedirs(W, exist_ok=True)
PAIRED = ["W0", "KSW0", "W1", "KSW1"]; RATES = ["primat", "nacre"]
jobs = {}
def add(x, tag, p, q, r, d, extra):                     # x = s f
    jobs["wb%g:%s|%s|%s|%s" % (x, tag, p, q, r)] = dict(S.job(p, q, r, d), ombh2=OMB0 * (1 + d)**x, **extra)
def quad(x, qs):
    for c, C, d in SETS:
        ex = dict(ratio=ROOT + "/ratio_%s_%s.json" % (c, C))
        if c == "c27": ex["cgrav"] = 2 / 7
        for p in PAIRED:
            for q in qs:
                for r in RATES: add(x, "%s:%s:%g" % (c, C, d), p, q, r, d, ex)
def const(x, qs, ds):
    for d in ds:
        for p in PAIRED:
            for q in qs:
                for r in RATES: add(x, "const:%g" % d, p, q, r, d, {})
quad(FMAX, QS)
const(1.0, QS, [d for d in CONST if d])
quad(FMIN, ["q205"])                                    # tests of the interpolation in ln Omega_b h^2
const(0.6, ["q205"], [-0.012, 0.012])
for x in (0.576, 0.6):                                  # direct runs for the cell at the threshold
    for p in ("KSW0", "KSW1"):
        add(x, "c0:0.92:0.01", p, "q171", "nacre", 0.01, dict(ratio=ROOT + "/ratio_c0_0.92.json"))
if __name__ == "__main__":
    shutil.copy(R507 + "/bbn.py", ROOT + "/drv/bbn_r509.py")
    json.dump(jobs, open(W + "/list.json", "w"))
    print(len(jobs), flush=True)
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", NUMBA_NUM_THREADS="1")
    mods = ",".join("PRyM.PRyM_" + m for m in ("init", "thermo", "eval_nTOp", "nTOp", "nuclear_net63", "main"))
    subprocess.run([ROOT + "/venv/bin/python", "-B", R507 + "/fork.py", ROOT, ROOT + "/drv/bbn_r509.py",
                    W + "/list.json", "12", mods], env=env, check=True)
