"""Merge the gap runs (after.json, 0.5 %) and the dm_e/dt reruns of all 1 % cases (dm.json) into
results.json and compute the passing windows in K_D."""
import json, math, os
import numpy as np
from scipy.interpolate import PchipInterpolator
ROOT = os.environ["R498_WORK"]
P = os.environ.get("R498_OUT", "experiments/R498/results.json")
R = json.load(open(P)); A = json.load(open(ROOT + "/after.json"))
S = R["standard"]
D = json.load(open(ROOT + "/dm.json"))
scale = S["nacre"]["DH"] / S["primat"]["DH"]
KD = [-4.0, -2.6, -1.39, -0.86, 0.0, 0.3, 0.6, 1.0, 2.0, 4.6]
NAMES = ["K%+.2f" % k for k in KD] + ["FW", "CH", "LQ"]
QS = ["q187", "q205", "q249"]
HE = {"LBT2026": (0.2458, 0.0013), "PDG2025": (0.245, 0.003), "EMPRESS": (0.2402, 0.0040)}
old = {(r["c"], r["case"], r["q"], r["C"]): r for r in R["rows"]}
SETS = [("c0", "0.92", 0.01), ("c0", "1.16", 0.01), ("c27", "0.68", 0.01), ("c27", "0.92", 0.01),
        ("c0", "0.46", 0.005), ("c0", "0.58", 0.005), ("c27", "0.40", 0.005), ("c27", "0.52", 0.005)]
KD1 = [-4.0, -2.6, -1.39, -0.86, 0.0, 0.3, 0.6, 1.0, 1.25, 1.5, 2.0, 4.6]
def grid(d):                                        # (K_D points, neutron-proton inputs) run for a shift
    return (KD1, ["q171"] + QS) if d == 0.01 else (KD, QS)
table = []
for c, C, d in SETS:
    Cs = "%g" % float(C)
    kds, qs = grid(d)
    for case in ["K%+.2f" % k for k in kds] + ["FW", "CH", "LQ"]:
        for q in qs:
            key = "%s|%s|%s|%s|%g|" % (c, case, q, Cs, d)
            src = D if d == 0.01 else A
            y, dp = src[key + "primat"]; dn = src[key + "nacre"][1] if key + "nacre" in src else None
            if dn is None or key + "primat" not in src:
                raise KeyError(key)
            table.append([c, float(C), 100 * d, case, q, round(y, 6), round(dp, 5), round(dn, 5)])
T = {(t[0], t[1], t[2], t[3], t[4]): t[5:] for t in table}

def ivs(g, ok):
    out = []
    for i, o in enumerate(ok):
        if o and (i == 0 or not ok[i - 1]): out.append([round(float(g[i]), 2), None])
        if o and (i == len(ok) - 1 or not ok[i + 1]): out[-1][1] = round(float(g[i]), 2)
    return out

g = np.linspace(-4, 4.6, 8601)
windows = []
for c, C, d in SETS:
    kds, qs = grid(d)
    C, d = float(C), 100 * d
    for j, rates in ((1, "primat"), (2, "nacre")):
        sd = math.hypot(0.028, S[rates]["sig"]["DH"])
        curves = {}
        for q in qs:
            v = [T[(c, C, d, "K%+.2f" % k, q)] for k in kds]
            curves[q] = (PchipInterpolator(kds, [x[0] for x in v])(g), PchipInterpolator(kds, [x[j] for x in v])(g))
        dok = {q: np.abs(curves[q][1] - 2.513) <= 1.96 * sd for q in qs}
        for name, (o, s) in list(HE.items()) + [("DH_only", (None, None))]:
            if name == "DH_only":
                ok = dok
            else:
                sh = math.hypot(s, S["primat"]["sig"]["Yp"])
                ok = {q: (np.abs(curves[q][0] - o) <= 1.96 * sh) & dok[q] for q in qs}
            sets = []
            for case in ("FW", "CH", "LQ"):
                for q in qs:
                    y, dh = T[(c, C, d, case, q)][0], T[(c, C, d, case, q)][j]
                    if abs(dh - 2.513) <= 1.96 * sd and (name == "DH_only" or abs(y - o) <= 1.96 * math.hypot(s, S["primat"]["sig"]["Yp"])):
                        sets.append(case + " " + q)
            windows.append(dict(c=c, C=C, shift_pct=d, rates=rates, helium=name,
                                some_input=ivs(g, np.logical_or.reduce([ok[q] for q in qs])),
                                every_input=ivs(g, np.logical_and.reduce([ok[q] for q in qs])),
                                per_input={q: ivs(g, ok[q]) for q in qs}, groups_passing=sets))
R["after_review"] = dict(dmdt_effect=dict(one_pct="Yp +0.00018..+0.00046, D/H -0.001..+0.030 (1e-5), against the same 1 % runs without the term",
                                          half_pct="Yp +0.00003..+0.00004, D/H -0.003..+0.005 (1e-5), five cases; not rerun"),
                         dmdt="all 1 % runs include the dm_e/dt term of the entropy equation; 0.5 % runs do not",
                         inputs_1pct=[1.71, 1.87, 2.05, 2.49], inputs_05pct=[1.87, 2.05, 2.49], helium=HE, DH=[2.513, 0.028], shift_is="u = ln(v/Lambda_QCD); for c = 2/7 v changes 9/7 times as much at fixed Planck mass",
                         columns=["c", "C", "shift_pct", "case", "q", "Yp", "DH_primat", "DH_nacre"], runs=table, windows=windows)
json.dump(R, open(P, "w"), separators=(",", ":"))
def f(iv): return "none" if not iv else " ".join("[%+.2f,%+.2f]" % tuple(i) for i in iv)
for w in windows:
    print(w["c"], w["C"], w["shift_pct"], w["rates"], w["helium"], "| some", f(w["some_input"]), "| every", f(w["every_input"]), "|", len(w["groups_passing"]), ",".join(x.replace(" q", ":") for x in w["groups_passing"]))
# pull ranges over all inputs (c0, 1 %)
Q4 = ["q171"] + QS
for he, (o, s_) in HE.items():
    sh = math.hypot(s_, S["primat"]["sig"]["Yp"])
    for grp, names in (("K<=0", ["K%+.2f" % k for k in KD1 if k <= 0]), ("K+4.6", ["K+4.60"]), ("FW+CH", ["FW", "CH"]), ("LQ", ["LQ"])):
        v = [(T[("c0", C, 1.0, n, q)][0] - o) / sh for n in names for q in Q4 for C in (0.92, 1.16)]
        print("pull", he, grp, round(min(v), 1), round(max(v), 1))
for grp, names in (("K+4.6", ["K+4.60"]), ("LQ", ["LQ"]), ("FW", ["FW"]), ("CH", ["CH"])):
    for j, r in ((1, "primat"), (2, "nacre")):
        v = [(T[("c0", C, 1.0, n, q)][j] - 2.513) / math.hypot(0.028, S[r]["sig"]["DH"]) for n in names for q in Q4 for C in (0.92, 1.16)]
        print("Dpull", grp, r, round(min(v), 1), round(max(v), 1))
def ok_(key, o, s_, j, r):
    y = T[key][0]; dh = T[key][j]
    return abs(y - o) <= 1.96 * math.hypot(s_, S["primat"]["sig"]["Yp"]) and abs(dh - 2.513) <= 1.96 * math.hypot(.028, S[r]["sig"]["DH"])
for he, (o, s_) in HE.items():
    for c, C, d in SETS[:4]:
        hit = ["%s:%s:%s" % (t[3], t[4], r) for t in table if (t[0], t[1], t[2]) == (c, float(C), 1.0)
               for j, r in ((1, "primat"), (2, "nacre")) if ok_((t[0], t[1], t[2], t[3], t[4]), o, s_, j, r)]
        print("hits", he, c, C, len(hit), "of", 15 * 4 * 2 + 0, hit if len(hit) < 8 else "")
