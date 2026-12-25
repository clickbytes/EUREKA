"""R500 gaps: more K_D points, c = 2/7 with all neutron-proton inputs at its least C, frozen 0.5 %."""
import json, os
from pool import run, ROOT
QS = {"q187": 1.87, "q205": 2.05, "q249": 2.49}
KD = [-4.0, -2.6, -1.39, -0.86, 0.0, 0.3, 0.6, 1.0, 2.0, 4.6]
CASES = {"K%+.2f" % k: dict(nuc="K", KD=k) for k in KD}
CASES.update({g: dict(nuc=g) for g in ("FW", "CH", "LQ")})
NEWK = ["K+0.30", "K+0.60", "K+1.00", "K+2.00"]
OLD = [c for c in CASES if c not in NEWK]
for C in (0.68, 0.46, 0.58, 0.40, 0.52):                     # u(T) tables not yet made
    for c, tag in ((0.0, "c0"), (2 / 7, "c27")):
        f = ROOT + "/ratio_%s_%s.json" % (tag, C)
        if not os.path.exists(f):
            import sys
            sys.path.insert(0, os.environ.get("R486_DIR", "experiments/R486"))
            from quadratic_medium import annihilation_ratio
            T = [30 * (0.005 / 30)**(i / 300) for i in range(301)]
            json.dump(dict(T=T, r=annihilation_ratio(c, C, T)), open(f, "w"))
jobs = {}
def add(c, case, q, C, d, rates):
    job = dict(mew=1, meb=1, gf=1, qslope=QS[q], rates=rates, **CASES[case])
    job.update(dv=d, ratio=ROOT + "/ratio_%s_%s.json" % (c, C), nodes=ROOT + "/nodes/%s.npz" % q)
    if c == "c27":
        job["cgrav"] = 2 / 7
    jobs["%s|%s|%s|%s|%g|%s" % (c, case, q, C, d, rates)] = job
for q in QS:
    for rates in ("primat", "nacre"):
        for case in NEWK:                                     # (1)
            for C in (0.92, 1.16):
                add("c0", case, q, C, 0.01, rates)
        for case in CASES:
            for C in (0.68, 0.92):                            # (2): 1 % in u, least C for c = 2/7
                add("c27", case, q, C, 0.01, rates)
            for C in (0.46, 0.58):                            # (3)
                add("c0", case, q, C, 0.005, rates)
            for C in (0.40, 0.52):                            # 0.5 % in u, least C for c = 2/7
                add("c27", case, q, C, 0.005, rates)
print(len(jobs), flush=True)
res = run(jobs, "after")
json.dump({k: [v["Yp"], v["DH"]] for k, v in res.items()}, open(ROOT + "/after.json", "w"))
print("done")
