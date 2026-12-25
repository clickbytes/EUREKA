"""R502/R503 check: stored PRyMordial runs and digitised curves, plus a second network (R500's, pure Python). ~15 s."""
import json, math, os
here = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(here, "data.json")))
P, R1, R2 = D["paper_v2"], D["run1"], D["run2"]
def at(k, x): return min(P[k], key=lambda p: abs(p[0] - x))[1]
def near(a, b, tol): assert abs(a - b) <= tol, (a, b, tol)

# paper slopes at +-1 %
py = (at("YP_pos", .01) - at("YP_neg", .01)) / .02 / .24678
pd = (at("DoverH_pos", .01) - at("DoverH_neg", .01)) / .02 / 2.4569
near(py, -2.81, .02); near(pd, -1.97, .02)
# PRyMordial: unchanged reverse rate reproduces them, changed does not
near(R1["constant"]["sY"], py, .1); near(R1["constant"]["sD"], pd, .15)
near(R1["changed_all"]["sY"], 1.55, .05); near(R1["changed_all"]["sD"], -25.3, .3)
assert min(abs(v["sY"] - py) for k, v in R1.items() if k.startswith("changed") and k != "changed_others") > 4
# full range of the figures, unchanged reverse rate
for h, x in ((.02, .02), (.05, .049997), (.1, .099994)):
    for s, l in (("pos", "p"), ("neg", "m")):
        r = R2["constant.%g.%s" % (h, l)]
        near(r[0], at("YP_" + s, x), .0025); near(r[1], at("DoverH_" + s, x), .008)

# second network (R500), Burns-like inputs
r500 = os.path.join(here, "..", "R500", "check.py")
ns = {"__file__": r500, "__name__": "r500"}
exec(open(r500).read().split("def near(")[0], ns)
kw = dict(me_w=True, me_p=True, gf=True, qs=2.493, K=dict(d=6.4), np_mode=("lin", .25), lam=.25)
grid = ns.get("GRID", {})
std = ns["run"](**grid)
for qrev, want in ((False, (-2.87, -1.88)), (True, (1.53, -24.7))):
    p, m = ns["run"](u=.01, qrev=qrev, **grid, **kw), ns["run"](u=-.01, qrev=qrev, **grid, **kw)
    got = [(p[k] - m[k]) / .02 / std[k] for k in ("Yp", "DH")]
    near(got[0], want[0], .08); near(got[1], want[1], .5)
    print("second network, reverse rate %s: Yp %+.2f, D/H %+.2f" % ("changed" if qrev else "unchanged", *got))

# R502: bounds from the stored runs, against the corrected ones quoted in arXiv:2503.15162
STD = (0.24688731803869873, 2.454486754073651)
ds = sorted([float(k[3:]) for k in R2 if k.startswith("mm.")] + [0.0])
val = lambda d, i: STD[i] if d == 0 else R2["mm.%g" % d][i]
def bounds(i, obs, sig):
    out = []
    for t in (obs - 2 * sig, obs + 2 * sig):
        for a, b in zip(ds, ds[1:]):
            if (val(a, i) - t) * (val(b, i) - t) <= 0:
                out.append(a + (t - val(a, i)) / (val(b, i) - val(a, i)) * (b - a))
    return sorted(out)
dh = bounds(1, 2.547, .025)
near(dh[0], -0.00197, 5e-5); near(dh[1], -0.00058, 3e-5)
assert abs(dh[0] / -0.0007 - 1) > .3          # plan's fail test
hs = math.log(val(.0005, 0) / val(-.0005, 0)) / .001
near(hs, 2.84, .05)
he = [math.log((0.245 + s * 0.006) / STD[0]) / hs for s in (-1, 1)]
assert abs((he[1] - he[0]) / 0.011 - 1) > .3
print("R502: helium %+.2f %+.2f %% (quoted -0.7 +0.4); D/H %+.3f %+.3f %% (quoted -0.07 -0.02)"
      % (he[0] * 100, he[1] * 100, dh[0] * 100, dh[1] * 100))
print("PASS R503")
