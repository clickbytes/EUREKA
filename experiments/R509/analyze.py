"""Pure Python analysis of R509. Baseline (fixed Omega_b h^2) runs are read from R507/results.json.
usage: R498_WORK=... python3 analyze.py  -> results.json"""
import json, os, sys, hashlib
from math import log, exp, hypot
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
OMB0 = 0.02230; SLOPES = [0.6, 1.0]; FREC = [0.58, 0.96]
FMAX, FMIN = 0.96, 0.348                                 # largest and smallest s f for the quadratic field
QS = ["q171", "q187", "q205", "q249"]; RATES = ["primat", "nacre"]
HE = {"LBT2026": (0.2458, 0.0013), "PDG2025": (0.245, 0.003)}; DH = (2.513, 0.028)
CONST = [-0.012, -0.005, 0.0, 0.005, 0.012]
SETS = [("c0", "0.92", 0.01), ("c0", "1.16", 0.01), ("c27", "0.68", 0.01), ("c27", "0.92", 0.01),
        ("c0", "0.46", 0.005), ("c0", "0.58", 0.005), ("c27", "0.4", 0.005), ("c27", "0.52", 0.005)]
QUADX = [("fixed", 0.0)] + [("s%g f%g" % (s, f), s * f) for s in SLOPES for f in FREC]

def lag(xs, x):
    out = []
    for i, a in enumerate(xs):
        p = 1.0
        for j, b in enumerate(xs):
            if i != j: p *= (x - b) / (a - b)
        out.append(p)
    return out

def base_runs():
    path = os.path.join(HERE, "../R507/results.json")
    raw = open(path, "rb").read()
    return json.loads(raw), hashlib.sha256(raw).hexdigest()

def analyse(new):
    B, _ = base_runs()
    S, old = B["standard"], B["runs"]
    std = {r: [log(S[r]["Yp"]), log(S[r]["DH"])] for r in RATES}
    def L(runs, k): return [log(v) for v in runs[k]]
    def at(tag, p, q, r, x, xmax):                       # linear in ln Omega_b h^2 between s f = 0 and xmax
        a = L(old, "%s|%s|%s|%s" % (tag, p, q, r))
        if x == 0: return a
        b = L(new, "wb%g:%s|%s|%s|%s" % (xmax, tag, p, q, r))
        return [a[m] + (b[m] - a[m]) * x / xmax for m in (0, 1)]
    def pulls(v, helium, r):
        o, s = HE[helium]
        return ((exp(v[0]) - o) / hypot(s, S["primat"]["sig"]["Yp"]), (exp(v[1]) - DH[0]) / hypot(DH[1], S[r]["sig"]["DH"]))
    quad = []
    for c, C, d in SETS:
        for helium in HE:
            for r in RATES:
                for n in ("W", "KSW"):
                    for he in (0, 1):
                        for name, x in QUADX:
                            cells = {}
                            for q in QS:
                                p = pulls(at("%s:%s:%g" % (c, C, d), n + str(he), q, r, x, FMAX), helium, r)
                                cells[q] = [round(p[0], 3), round(p[1], 3), all(abs(z) <= 1.96 for z in p)]
                            quad.append(dict(c=c, C=C, shift_pct=100 * d, helium=helium, rates=r, counting=n, he=he,
                                             baryon=name, inputs=cells, passing=[q for q in QS if cells[q][2]]))
    xs = [-0.012 + 0.00002 * i for i in range(1201)]
    weights = [lag(CONST, x) for x in xs]
    def ivs(ok):
        out = []
        for i, o in enumerate(ok):
            if o and (i == 0 or not ok[i - 1]): out.append([round(100 * xs[i], 3), None])
            if o and (i == len(ok) - 1 or not ok[i + 1]): out[-1][1] = round(100 * xs[i], 3)
        return out
    const = []
    for n in ("W", "KSW"):
        for he in (0, 1):
            for r in RATES:
                for helium in HE:
                    for slope in [0.0] + SLOPES:
                        masks = {}
                        for q in QS:
                            nodes = [std[r] if d == 0 else at("const:%g" % d, n + str(he), q, r, slope, 1.0) for d in CONST]
                            m = {k: [] for k in ("He", "DH", "joint")}
                            for w in weights:
                                a, b = pulls([sum(w[k] * nodes[k][j] for k in range(5)) for j in (0, 1)], helium, r)
                                a, b = abs(a) <= 1.96, abs(b) <= 1.96
                                m["He"].append(a); m["DH"].append(b); m["joint"].append(a and b)
                            masks[q] = m
                        const.append(dict(counting=n, he=he, rates=r, helium=helium, slope=slope, ranges_pct={
                            k: dict(any_input=ivs([any(masks[q][k][i] for q in QS) for i in range(len(xs))]),
                                    all_inputs=ivs([all(masks[q][k][i] for q in QS) for i in range(len(xs))]))
                            for k in ("He", "DH", "joint")}))
    # interpolation test: direct runs at the smallest s f (quadratic) and s = 0.6 (constant)
    err = [0.0, 0.0]; n_test = 0
    for k in new:
        head, p, q, r = k.split("|")
        x, tag = head[2:].split(":", 1)
        x = float(x); xmax = 1.0 if tag.startswith("const") else FMAX
        if x == xmax: continue
        v = at(tag, p, q, r, x, xmax); n_test += 1
        err = [max(err[m], abs(exp(v[m]) - new[k][m])) for m in (0, 1)]
    return dict(quadratic=quad, constant_shift=const, interpolation_error_max_Yp_DH=[round(err[0], 7), round(err[1], 5)],
                interpolation_tests=n_test)

if __name__ == "__main__":
    W = os.environ.get("R498_WORK", "/tmp/r498-work")
    new = {}
    for l in open(W + "/jobs/r509/list.res.jsonl"):
        x = json.loads(l); new[x["n"]] = [x["Yp"], x["DH"]]
    R = dict(baseline="experiments/R507/results.json", baseline_sha256=base_runs()[1], runs=new)
    R["analysis"] = analyse(new)
    json.dump(R, open(os.path.join(HERE, "results.json"), "w"), separators=(",", ":"))
    a = R["analysis"]
    print("interp", a["interpolation_error_max_Yp_DH"], a["interpolation_tests"])
