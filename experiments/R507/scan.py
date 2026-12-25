"""All R507 runs. usage: python3 scan.py ; work dir R498_WORK (venv/, run_std/, nodes/, ratio_*.json)."""
import os, json, subprocess, shutil
ROOT = os.environ.get("R498_WORK", "/tmp/r498-work"); HERE = os.path.dirname(os.path.abspath(__file__))
W = ROOT + "/jobs/r507"; os.makedirs(W, exist_ok=True)
QS = {"q171": 1.71, "q187": 1.87, "q205": 2.05, "q249": 2.49}
CONST = [-0.012, -0.005, 0.005, 0.012]
SETS = [("c0", "0.92", 0.01), ("c0", "1.16", 0.01), ("c27", "0.68", 0.01), ("c27", "0.92", 0.01),
        ("c0", "0.46", 0.005), ("c0", "0.58", 0.005), ("c27", "0.4", 0.005), ("c27", "0.52", 0.005)]
PAIR = {"W": (-1.72, -3.20), "KSW": (-0.76, -6.96)}
POINTS = {n + "%d" % he: (kd, ka, he) for n, (kd, ka) in PAIR.items() for he in (0, 1)}
POINTS.update({"g%d%d" % (i, j): (kd, ka, 0) for i, kd in enumerate((-2.0, -1.1, -0.2)) for j, ka in enumerate((-8.2, -5.45, -2.7))})
POINTS["old"] = (-0.86, 2.3, 0)
def job(p, q, rates, d):
    kd, ka, he = POINTS[p]
    out = dict(mew=1, meb=1, gf=1, dmdt=1, qslope=QS[q], rates=rates, nuc="G", KD=kd, Kas=ka, he=he, dv=d,
               nodes=ROOT + "/nodes/%s.npz" % q)
    if he:                                           # 1301.1738 eqs. 5.1, 5.2 from this pair
        out.update(K3=0.12 * ka + 1.41 * kd, K4=0.037 * ka + 0.74 * kd)
    return out
# Paired points: all four inputs, both rate sets. Grid points: input 2.05 and NACRE II only; other inputs and
# PRIMAT follow from the paired points by additivity in ln Y (checked by the "chk" runs).
PAIRED = [p for p in POINTS if p[:-1] in PAIR]
GRID = [p for p in POINTS if p not in PAIRED]
jobs = {}
def add(tag, p, q, rates, d, **extra):
    jobs["%s|%s|%s|%s" % (tag, p, q, rates)] = dict(job(p, q, rates, d), **extra)
def each(tag, d, **extra):
    for p in PAIRED:
        for q in QS:
            for rates in ("primat", "nacre"):
                add(tag, p, q, rates, d, **extra)
    for p in GRID:
        add(tag, p, "q205", "nacre", d, **extra)
def exps(tag, d, **extra):                           # exponent of |a_s| in the n + p rate (base 2)
    for n in (0.5, 1):
        for p in ("W0", "KSW0"):
            for rates in ("primat", "nacre"):
                add("x%g:%s" % (n, tag), p, "q205", rates, d, asexp=n, **extra)
def chk(tag, d, **extra):
    for p in ("g00", "g22"):
        add(tag, p, "q171", "primat", d, **extra); add(tag, p, "q249", "primat", d, **extra)
for d in CONST:
    each("const:%g" % d, d)
    exps("const:%g" % d, d)
chk("const:0.012", 0.012)
for c, C, d in SETS:
    ex = dict(ratio=ROOT + "/ratio_%s_%s.json" % (c, C))
    if c == "c27":
        ex["cgrav"] = 2 / 7
    tag = "%s:%s:%g" % (c, C, d)
    each(tag, d, **ex)
    exps(tag, d, **ex)
    if d == 0.01:                                    # linear (1 + K d)^2 instead of exp, paired points
        for p in ("W0", "KSW0"):
            for rates in ("primat", "nacre"):
                add("lin:" + tag, p, "q205", rates, d, asmode="linear", **ex)
    if tag == "c0:0.92:0.01":
        chk(tag, d, **ex)
if __name__ == "__main__":
    shutil.copy(HERE + "/bbn.py", ROOT + "/drv/bbn_r507.py")
    json.dump(jobs, open(W + "/list.json", "w"))
    print(len(jobs), flush=True)
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", NUMBA_NUM_THREADS="1")
    mods = ",".join("PRyM.PRyM_" + m for m in ("init", "thermo", "eval_nTOp", "nTOp", "nuclear_net63", "main"))
    subprocess.run([ROOT + "/venv/bin/python", "-B", HERE + "/fork.py", ROOT, ROOT + "/drv/bbn_r507.py",
                    W + "/list.json", "12", mods], env=env, check=True)
