"""Collect runs into experiments/R498/results.json and print the tables."""
import json, math, os
import numpy as np
from scipy.interpolate import PchipInterpolator
from pool import ROOT
OUT = os.environ.get("R498_OUT", "experiments/R498/results.json")
nu = json.load(open(ROOT + "/nuis.json")); cst = json.load(open(ROOT + "/cst.json"))
con = json.load(open(ROOT + "/const.json"))
runs = dict(cst)
for C in (0.92, 1.16, 0.25, 0.3):
    runs.update(json.load(open(ROOT + "/t%s.json" % C)))
CASES = ["K-4.00", "K-2.60", "K-1.39", "K-0.86", "K+0.00", "K+4.60", "FW", "CH", "LQ"]
CS = ["const", "0.25", "0.3", "0.92", "1.16"]
QS = ["q187", "q205", "q249"]

theory, grav = {}, {}
for r in ("primat", "nacre"):
    base = nu[r + "_std"]
    part = {}
    for x in ("npdg", "dpHe3g", "ddHe3n", "ddtp", "tpag", "tdan", "He3ntp", "He3dap", "tau0", "ombh2"):
        p, m = nu["%s_%s_1" % (r, x)], nu["%s_%s_-1" % (r, x)]
        part[x] = {k: (p[k] - m[k]) / 2 for k in ("Yp", "DH")}
    theory[r] = dict(Yp=base["Yp"], DH=base["DH"], part=part,
                     sig={k: math.sqrt(sum(v[k]**2 for v in part.values())) for k in ("Yp", "DH")})
    theory[r]["dlnDH_dlnombh2"] = part["ombh2"]["DH"] / base["DH"] / (0.00015 / 0.02230)
    theory[r]["dlnYp_dlnombh2"] = part["ombh2"]["Yp"] / base["Yp"] / (0.00015 / 0.02230)
    p, m = nu[r + "_grav_1"], nu[r + "_grav_-1"]      # per unit ln G_N
    grav[r] = {k: math.log(p[k] / m[k]) / math.log(1.01 / 0.99) / (4 / 7) for k in ("Yp", "DH")}
# Yp: add 0.0002 quoted theory floor (LBT V eq. 19) in quadrature
for t in theory.values():
    t["sig"]["Yp"] = math.hypot(t["sig"]["Yp"], 0.0002)

OBS_Yp = {"LBT2026": (0.2458, 0.0013), "Aver2015": (0.2449, 0.0040), "EMPRESS": (0.2402, 0.0040)}
OBS_DH = (2.513, 0.028)

def points(c, case, q, C, key, tail=""):
    pre = "%s|%s|q205|%s|" % (c, case, C) if c == "c27" else "%s|%s|%s|%s|" % (c, case, q, C)
    pts = {0.0: theory["nacre" if tail else "primat"][key]}
    if c == "c27":
        pts = {0.0: theory["primat"][key]}
    for name, v in runs.items():
        if name.startswith(pre):
            rest = name[len(pre):].split("|")
            if (rest[1:] or [""]) == [tail]:
                pts[float(rest[0])] = v[key]
    x = sorted(pts)
    return np.array(x), np.array([pts[i] for i in x])

def allowed(x, y, obs, sig):
    """frozen shifts (per cent) inside the computed range with |y - obs| <= 1.96 sig"""
    g = np.linspace(x[0], x[-1], 4001)
    ok = np.abs(PchipInterpolator(x, y)(g) - obs) <= 1.96 * sig
    iv = []
    for i, o in enumerate(ok):
        if o and (i == 0 or not ok[i - 1]): iv.append([round(100 * g[i], 3), None])
        if o and (i == len(ok) - 1 or not ok[i + 1]): iv[-1][1] = round(100 * g[i], 3)
    return iv

res = []
for c in ("c0", "c27"):
    for case in CASES:
        for q in (QS if c == "c0" else ["q205"]):
            for C in CS:
                if c == "c27" and C != "const" and case.startswith("zz"): continue
                row = dict(c=c, case=case, q=q, C=C)
                x, y = points(c, case, q, C, "Yp")
                xd, yd = points(c, case, q, C, "DH")
                if 0.01 not in x: continue
                row["range_pct"] = [100 * x[0], 100 * x[-1]]
                row["x"] = [round(100 * a, 2) for a in x]
                row["Yp"] = [round(float(a), 6) for a in y]
                row["DH"] = [round(float(a), 5) for a in yd]
                i = list(x).index(0.01)
                pull, ok = {}, {}
                for name, (o, s) in OBS_Yp.items():
                    sg = math.hypot(s, theory["primat"]["sig"]["Yp"])
                    pull[name] = (y[i] - o) / sg
                    ok["He_" + name] = allowed(x, y, o, sg)
                for r in ("primat", "nacre"):
                    sg = math.hypot(OBS_DH[1], theory[r]["sig"]["DH"])
                    # NACRE II: direct runs where made, else the PRIMAT curve rescaled by the standard ratio
                    yr = yd * theory[r]["DH"] / theory["primat"]["DH"]
                    pull["D_" + r] = (yr[i] - OBS_DH[0]) / sg
                    ok["D_" + r] = allowed(xd, yr, OBS_DH[0], sg)
                    # baryon density following the frozen shift (m_e degeneracy of the CMB fit)
                    yw = yr * (1 + xd)**theory[r]["dlnDH_dlnombh2"]
                    pull["Dwb_" + r] = (yw[i] - OBS_DH[0]) / sg
                    ok["Dwb_" + r] = allowed(xd, yw, OBS_DH[0], sg)
                row["pull_at_1pct"] = {k: round(float(v), 2) for k, v in pull.items()}
                row["allowed_pct"] = ok
                res.append(row)

# check of the NACRE rescaling against direct constant runs
dev = []
for case in ("FW", "CH", "LQ"):
    for d in ("-0.01", "0.01"):
        a = runs["c0|%s|q205|const|%s|nacre" % (case, d)]["DH"] / theory["nacre"]["DH"]
        b = runs["c0|%s|q205|const|%s" % (case, d)]["DH"] / theory["primat"]["DH"]
        dev.append(abs(a / b - 1))
rev = {}
for case in CASES[:6]:
    p, m = runs["c0|%s|q205|const|0.01|rev" % case], runs["c0|%s|q205|const|-0.01|rev" % case]
    rev[case] = {k: math.log(p[k] / m[k]) / math.log(1.01 / 0.99) for k in ("Yp", "DH")}
slopes = {}
for case in CASES:
    for q in QS:
        e = {}
        for k in ("Yp", "DH"):
            p, m = runs["c0|%s|%s|const|0.01" % (case, q)][k], runs["c0|%s|%s|const|-0.01" % (case, q)][k]
            e[k] = math.log(p / m) / math.log(1.01 / 0.99)
            p, m = runs["c27|%s|q205|const|0.01" % case][k], runs["c27|%s|q205|const|-0.01" % case][k]
            e[k + "_c27_q205"] = math.log(p / m) / math.log(1.01 / 0.99)
        slopes["%s|%s" % (case, q)] = e
ratios = {}
for c in ("c0", "c27"):
    for C in CS[1:]:
        t = json.load(open(ROOT + "/ratio_%s_%s.json" % (c, C)))
        ratios["%s|%s" % (c, C)] = {str(T): round(t["r"][min(range(len(t["T"])), key=lambda i: abs(t["T"][i] - T))], 3)
                                   for T in (10, 1, 0.8, 0.1, 0.07, 0.03)}
json.dump(dict(code=dict(name="PRyMordial", commit="725d8a8db3ad5ea2630580d825c9d0d69ed76533"),
               standard={r: {k: theory[r][k] for k in ("Yp", "DH", "sig", "dlnDH_dlnombh2", "dlnYp_dlnombh2")} for r in theory},
               theory_parts=theory["primat"]["part"], grav_dlnY_dlnGN=grav, obs=dict(Yp=OBS_Yp, DH=OBS_DH),
               response_slopes=con["slopes"], scan_slopes=slopes, reverse_only=rev,
               nacre_rescaling_max_dev=max(dev), ratios=ratios, rows=res),
          open(OUT, "w"), separators=(",", ":"))

print(json.dumps({r: (theory[r]["Yp"], theory[r]["DH"], theory[r]["sig"]) for r in theory}))
print("parts", {k: {a: round(b, 5) for a, b in v.items()} for k, v in theory["primat"]["part"].items()})
print("grav", grav, "ombh2", theory["primat"]["dlnDH_dlnombh2"], theory["primat"]["dlnYp_dlnombh2"], "nacre dev", max(dev))
print("reverse-only", {k: (round(v["Yp"], 2), round(v["DH"], 2)) for k, v in rev.items()})
for k, v in slopes.items():
    print(k, {a: round(b, 2) for a, b in v.items()})
def f(iv): return "none" if not iv else " ".join("[%+.2f,%+.2f]" % tuple(i) for i in iv)
for r in res:
    a = r["allowed_pct"]; p = r["pull_at_1pct"]
    print(r["c"], r["case"], r["q"], r["C"], "| pull", p["LBT2026"], p["Aver2015"], p["EMPRESS"], p["D_primat"], p["D_nacre"],
          "|", f(a["He_LBT2026"]), "|", f(a["He_Aver2015"]), "|", f(a["He_EMPRESS"]), "| D", f(a["D_primat"]), f(a["D_nacre"]), "| wb", f(a["Dwb_nacre"]))
