"""All frozen 1 % cases with the dm_e/dt term ("dmdt"), K_D = +1.25 and +1.5 added, and a fourth
neutron-proton input 1.71 MeV (1.87 - 0.16), which needs its own weak-rate tables."""
import json
import numpy as np
from pool import run, ROOT
QS = {"q171": 1.71, "q187": 1.87, "q205": 2.05, "q249": 2.49}
KD = [-4.0, -2.6, -1.39, -0.86, 0.0, 0.3, 0.6, 1.0, 1.25, 1.5, 2.0, 4.6]
CASES = {"K%+.2f" % k: dict(nuc="K", KD=k) for k in KD}
CASES.update({g: dict(nuc=g) for g in ("FW", "CH", "LQ")})
NODES = [float(x) for x in np.load(ROOT + "/nodes/q187.npz")["d"]]
jobs = {"q171_%02d" % i: dict(mew=1, meb=1, gf=1, qslope=1.71, dv=d, save=ROOT + "/nodes/q171_%02d.npz" % i)
        for i, d in enumerate(NODES)}
run(jobs, "nodes")
z = [np.load(ROOT + "/nodes/q171_%02d.npz" % i) for i in range(len(NODES))]
np.savez(ROOT + "/nodes/q171.npz", d=np.array(NODES), **{"v%d" % k: np.stack([a["v%d" % k] for a in z]) for k in range(9)})
print("nodes done", flush=True)
jobs = {}
for c, C in (("c0", 0.92), ("c0", 1.16), ("c27", 0.68), ("c27", 0.92)):
    for case in CASES:
        for q in QS:
            for rates in ("primat", "nacre"):
                job = dict(mew=1, meb=1, gf=1, qslope=QS[q], rates=rates, dmdt=1, dv=0.01, **CASES[case])
                job.update(ratio=ROOT + "/ratio_%s_%s.json" % (c, C), nodes=ROOT + "/nodes/%s.npz" % q)
                if c == "c27":
                    job["cgrav"] = 2 / 7
                jobs["%s|%s|%s|%g|0.01|%s" % (c, case, q, C, rates)] = job
print(len(jobs), flush=True)
res = run(jobs, "dm")
json.dump({k: [v["Yp"], v["DH"]] for k, v in res.items()}, open(ROOT + "/dm.json", "w"))
print("done")
