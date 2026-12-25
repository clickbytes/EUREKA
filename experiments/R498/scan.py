"""All finite-shift runs: constant and u(T), K_D scan and three nuclear groups, c = 0 and 2/7."""
import json, math
from pool import run, ROOT
NODES = [-.06, -.04, -.025, -.015, -.008, -.004, 0, .004, .008, .015, .025, .04, .055, .075, .1, .14]
QS = {"q187": 1.87, "q205": 2.05, "q249": 2.49}
ALL = dict(mew=1, meb=1, gf=1)
KD = [-4.0, -2.6, -1.39, -0.86, 0.0, 4.6]
CASES = {"K%+.2f" % k: dict(nuc="K", KD=k) for k in KD}
CASES.update({g: dict(nuc=g) for g in ("FW", "CH", "LQ")})

# 1. weak-rate tables at constant shifts
import numpy as np
jobs = {}
for q, qv in QS.items():
    for i, d in enumerate(NODES):
        jobs["%s_%02d" % (q, i)] = dict(ALL, qslope=qv, dv=d, save=ROOT + "/nodes/%s_%02d.npz" % (q, i))
import os
os.makedirs(ROOT + "/nodes", exist_ok=True)
run(jobs, "nodes")
for q in QS:
    z = [np.load(ROOT + "/nodes/%s_%02d.npz" % (q, i)) for i in range(len(NODES))]
    np.savez(ROOT + "/nodes/%s.npz" % q, d=np.array(NODES), **{"v%d" % k: np.stack([a["v%d" % k] for a in z]) for k in range(9)})
print("nodes done", flush=True)

# 2. nuisance: rates, lifetime, baryon density; gravity response
jobs = {}
for r in ("primat", "nacre"):
    jobs["%s_std" % r] = dict(rates=r)
    for x in ("npdg", "dpHe3g", "ddHe3n", "ddtp", "tpag", "tdan", "He3ntp", "He3dap"):
        for s in (1, -1):
            jobs["%s_%s_%d" % (r, x, s)] = dict(rates=r, p={x: s})
    for s in (1, -1):
        jobs["%s_tau0_%d" % (r, s)] = dict(rates=r, tau0=878.4 + 0.5 * s)
        jobs["%s_ombh2_%d" % (r, s)] = dict(rates=r, ombh2=0.02230 + 0.00015 * s)
        jobs["%s_grav_%d" % (r, s)] = dict(rates=r, cgrav=2 / 7, dv=0.01 * s)
json.dump(run(jobs, "nuis"), open(ROOT + "/nuis.json", "w"))
print("nuisance done", flush=True)

def spec(case, q, rates="primat"):
    return dict(ALL, qslope=QS[q], rates=rates, **CASES[case])

# 3. constant shifts
jobs = {}
for case in CASES:
    for q in QS:
        for d in (-.01, -.005, -.003, .003, .005, .01, .015):
            jobs["c0|%s|%s|const|%g" % (case, q, d)] = dict(spec(case, q), dv=d)
    for d in (-.01, -.005, -.003, .003, .005, .01, .015):
        jobs["c27|%s|q205|const|%g" % (case, d)] = dict(spec(case, "q205"), dv=d, cgrav=2 / 7)
        if case in ("FW", "CH", "LQ"):
            jobs["c0|%s|q205|const|%g|nacre" % (case, d)] = dict(spec(case, "q205", "nacre"), dv=d)
    if case.startswith("K"):
        for d in (-.01, .01):
            jobs["c0|%s|q205|const|%g|rev" % (case, d)] = dict(spec(case, "q205"), dv=d, npmode="rev")
json.dump(run(jobs, "cst"), open(ROOT + "/cst.json", "w"))
print("constant done", flush=True)

# 4. u(T)
for C in (0.92, 1.16, 0.25, 0.3):
    jobs = {}
    for case in CASES:
        for q in QS:
            for d in (-.005, -.003, .003, .005, .01):
                jobs["c0|%s|%s|%g|%g" % (case, q, C, d)] = dict(spec(case, q), dv=d, ratio=ROOT + "/ratio_c0_%s.json" % C, nodes=ROOT + "/nodes/%s.npz" % q)
        for d in (.003, .005, .01):
            jobs["c27|%s|q205|%g|%g" % (case, C, d)] = dict(spec(case, "q205"), dv=d, cgrav=2 / 7, ratio=ROOT + "/ratio_c27_%s.json" % C, nodes=ROOT + "/nodes/q205.npz")
    json.dump(run(jobs, "t%s" % C), open(ROOT + "/t%s.json" % C, "w"))
    print("C", C, "done", flush=True)
