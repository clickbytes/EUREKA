"""Pure Python analysis of the R507 runs. usage: R498_WORK=... python3 analyze.py  -> results.json
(check.py re-runs analyse() on the stored runs)."""
import json, os
from math import log, exp, hypot
HERE = os.path.dirname(os.path.abspath(__file__))
QS = ["q171", "q187", "q205", "q249"]; RATES = ["primat", "nacre"]
HE = {"LBT2026": (0.2458, 0.0013), "PDG2025": (0.245, 0.003)}; DH = (2.513, 0.028)
PAIR = {"W": (-1.72, -3.20), "KSW": (-0.76, -6.96)}; SIG = {"W": (0.30, 0.49), "KSW": (0.57, 1.23)}
GKD = [-2.0, -1.1, -0.2]; GKA = [-8.2, -5.45, -2.7]
CONST = [-0.012, -0.005, 0.0, 0.005, 0.012]
SETS = [("c0", "0.92", 0.01), ("c0", "1.16", 0.01), ("c27", "0.68", 0.01), ("c27", "0.92", 0.01),
        ("c0", "0.46", 0.005), ("c0", "0.58", 0.005), ("c27", "0.4", 0.005), ("c27", "0.52", 0.005)]

def lag(xs, x):
    out = []
    for i, a in enumerate(xs):
        p = 1.0
        for j, b in enumerate(xs):
            if i != j: p *= (x - b) / (a - b)
        out.append(p)
    return out

def analyse(R):
    S, runs = R["standard"], R["runs"]
    def L(tag, p, q, r):
        y, d = runs["%s|%s|%s|%s" % (tag, p, q, r)]
        return (log(y), log(d))
    def grid_ref(tag, kd, ka):                       # input 2.05, NACRE II, he = 0
        a, b = lag(GKD, kd), lag(GKA, ka)
        return [sum(a[i] * b[j] * L(tag, "g%d%d" % (i, j), "q205", "nacre")[m] for i in range(3) for j in range(3))
                for m in (0, 1)]
    def nearest(kd, ka):
        return min(PAIR, key=lambda n: hypot(kd - PAIR[n][0], (ka - PAIR[n][1]) / 3)) + "0"
    def anypoint(tag, kd, ka, q, r):                 # additivity in ln Y for other inputs and rates
        g, n = grid_ref(tag, kd, ka), nearest(kd, ka)
        return [g[m] + L(tag, n, q, r)[m] - L(tag, n, "q205", "nacre")[m] for m in (0, 1)]
    def paired(tag, n, he, q, r, dk=0, da=0, ex=2):  # direct run, plus grid differences for +-1 sigma
        v = L(tag, n + str(he), q, r)
        if ex != 2:                                  # |a_s| exponent: shift measured at input 2.05, he = 0
            x, b = L("x%g:%s" % (ex, tag), n + "0", "q205", r), L(tag, n + "0", "q205", r)
            v = [v[m] + x[m] - b[m] for m in (0, 1)]
        if not (dk or da): return list(v)
        kd, ka = PAIR[n]; s = SIG[n]
        g0, g1 = grid_ref(tag, kd, ka), grid_ref(tag, kd + dk * s[0], ka + da * s[1])
        return [v[m] + g1[m] - g0[m] for m in (0, 1)]
    def pulls(v, helium, r):
        o, s = HE[helium]
        return ((exp(v[0]) - o) / hypot(s, S["primat"]["sig"]["Yp"]), (exp(v[1]) - DH[0]) / hypot(DH[1], S[r]["sig"]["DH"]))
    std = {r: [log(S[r]["Yp"]), log(S[r]["DH"])] for r in RATES}
    xs = [-0.012 + 0.00002 * i for i in range(1201)]
    weights = [lag(CONST, x) for x in xs]
    def ivs(ok):
        out = []
        for i, o in enumerate(ok):
            if o and (i == 0 or not ok[i - 1]): out.append([round(100 * xs[i], 3), None])
            if o and (i == len(ok) - 1 or not ok[i + 1]): out[-1][1] = round(100 * xs[i], 3)
        return out
    const = []
    for n in PAIR:
        for he in (0, 1):
            for r in RATES:
                for helium in HE:
                    for err, ex in (("central", 2), ("1sigma", 2), ("central", 1), ("central", 0.5)):
                        steps = [(0, 0)] if err == "central" else [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
                        masks = {}
                        for q in QS:
                            tot = {k: [False] * len(xs) for k in ("He", "DH", "joint")}
                            for dk, da in steps:
                                nodes = [std[r] if d == 0 else paired("const:%g" % d, n, he, q, r, dk, da, ex) for d in CONST]
                                for i, w in enumerate(weights):
                                    v = [sum(w[k] * nodes[k][m] for k in range(5)) for m in (0, 1)]
                                    a, b = pulls(v, helium, r)
                                    a, b = abs(a) <= 1.96, abs(b) <= 1.96
                                    tot["He"][i] |= a; tot["DH"][i] |= b; tot["joint"][i] |= a and b
                            masks[q] = tot
                        row = dict(counting=n, he=he, rates=r, helium=helium, response=err, as_exponent=ex, ranges_pct={})
                        for k in ("He", "DH", "joint"):
                            row["ranges_pct"][k] = dict(
                                any_input=ivs([any(masks[q][k][i] for q in QS) for i in range(len(xs))]),
                                all_inputs=ivs([all(masks[q][k][i] for q in QS) for i in range(len(xs))]),
                                per_input={q: ivs(masks[q][k]) for q in QS})
                        const.append(row)
    quad = []
    for c, C, d in SETS:
        tag = "%s:%s:%g" % (c, C, d)
        for helium in HE:
            for r in RATES:
                for n in PAIR:
                    for he in (0, 1):
                        cells = {}
                        for q in QS:
                            p = pulls(paired(tag, n, he, q, r), helium, r)
                            p1 = any(all(abs(x) <= 1.96 for x in pulls(paired(tag, n, he, q, r, i, j), helium, r))
                                     for i in (-1, 0, 1) for j in (-1, 0, 1))
                            alt = {"%g" % x: [round(y, 2) for y in pulls(paired(tag, n, he, q, r, ex=x), helium, r)] for x in (0.5, 1)}
                            cells[q] = dict(pulls_as_exponent=alt, pull_He=round(p[0], 2), pull_DH=round(p[1], 2),
                                            passes=all(abs(x) <= 1.96 for x in p), passes_within_1sigma=p1)
                        quad.append(dict(c=c, C=C, shift_pct=100 * d, helium=helium, rates=r, counting=n, he=he, inputs=cells))
                # envelope of both countings, he = 0, and the old positive singlet point
                hit, n_ok = {q: [] for q in QS}, 0
                for i in range(19):
                    for j in range(23):
                        kd, ka = -2.0 + 0.1 * i, -8.2 + 0.25 * j
                        for q in QS:
                            a, b = pulls(anypoint(tag, kd, ka, q, r), helium, r)
                            if abs(a) <= 1.96 and abs(b) <= 1.96: hit[q].append((kd, ka))
                env = {q: (dict(KD=[round(min(x[0] for x in h), 2), round(max(x[0] for x in h), 2)],
                                Kas=[round(min(x[1] for x in h), 2), round(max(x[1] for x in h), 2)],
                                fraction=round(len(h) / (19 * 23), 3)) if h else None) for q, h in hit.items()}
                old = {q: [round(x, 2) for x in pulls(L(tag, "old", "q205", "nacre"), helium, "nacre")] for q in ["q205"]}
                quad.append(dict(c=c, C=C, shift_pct=100 * d, helium=helium, rates=r, counting="envelope", inputs=env,
                                 old_singlet_q205_nacre=old["q205"]))
    # sensitivities d ln / d ln v per unit K (input 2.05, NACRE II, +-0.5 % constant shifts)
    sens = {}
    for n, (kd, ka) in PAIR.items():
        def slope(a, b):
            p, m = grid_ref("const:0.005", a, b), grid_ref("const:-0.005", a, b)
            return [(p[k] - m[k]) / log(1.005 / 0.995) for k in (0, 1)]
        v = slope(kd, ka)
        sens[n] = dict(slope_Yp_DH=[round(x, 3) for x in v],
                       per_unit_KD=[round((slope(kd + .1, ka)[k] - slope(kd - .1, ka)[k]) / .2, 3) for k in (0, 1)],
                       per_unit_Kas=[round((slope(kd, ka + .5)[k] - slope(kd, ka - .5)[k]) / 1.0, 3) for k in (0, 1)])
    # checks of the shortcuts, as differences in Yp (abs) and D/H (1e-5)
    val = {"grid_vs_direct": [], "additivity_vs_direct": [], "linear_minus_exp": []}
    for tag in sorted({k.split("|")[0] for k in runs if not k.startswith(("lin:", "x"))}):
        for n, (kd, ka) in PAIR.items():
            g, v = grid_ref(tag, kd, ka), L(tag, n + "0", "q205", "nacre")
            val["grid_vs_direct"].append([exp(g[0]) - exp(v[0]), exp(g[1]) - exp(v[1])])
    for k in runs:
        tag, p, q, r = k.split("|")
        if tag.startswith("x"):
            continue
        if tag.startswith("lin:"):
            a, b = runs[k], runs["%s|%s|%s|%s" % (tag[4:], p, q, r)]
            val["linear_minus_exp"].append([a[0] - b[0], a[1] - b[1]])
        elif p.startswith("g") and q != "q205":
            i, j = int(p[1]), int(p[2])
            v = anypoint(tag, GKD[i], GKA[j], q, r)
            val["additivity_vs_direct"].append([exp(v[0]) - runs[k][0], exp(v[1]) - runs[k][1]])
    eff = {}
    for n in PAIR:
        for ex in (0.5, 1):
            for tag in ("const:-0.005", "const:0.005", "c0:0.92:0.01", "c0:1.16:0.01"):
                a, b = runs["x%g:%s|%s0|q205|nacre" % (ex, tag, n)], runs["%s|%s0|q205|nacre" % (tag, n)]
                eff["%s|%g|%s" % (n, ex, tag)] = dict(dYp=round(a[0] - b[0], 6), dDH=round(a[1] - b[1], 4))
    worst = {k: [round(max(abs(x[0]) for x in v), 6), round(max(abs(x[1]) for x in v), 4), len(v)] for k, v in val.items()}
    return dict(constant_shift=const, quadratic=quad, sensitivity=sens, shortcut_errors_max_Yp_DH_n=worst, as_exponent_effect=eff)

if __name__ == "__main__":
    W = os.environ.get("R498_WORK", "/tmp/r498-work")
    S = json.load(open(os.path.join(HERE, "../R498/results.json")))["standard"]
    runs = {}
    for l in open(W + "/jobs/r507/list.res.jsonl"):
        x = json.loads(l); runs[x["n"]] = [x["Yp"], x["DH"]]
    R = dict(standard=S, obs=dict(Yp=HE, DH=DH), runs=runs)
    R["analysis"] = analyse(R)
    json.dump(R, open(os.path.join(HERE, "results.json"), "w"), separators=(",", ":"))
    a = R["analysis"]
    print(a["shortcut_errors_max_Yp_DH_n"]); print(a["sensitivity"]); print(a["as_exponent_effect"])
    for w in a["constant_shift"]:
        print(w["counting"], w["he"], w["rates"], w["helium"], w["response"], w["as_exponent"], {k: (v["any_input"], v["all_inputs"]) for k, v in w["ranges_pct"].items()})
    for w in a["quadratic"]:
        h = (w["c"], w["C"], w["shift_pct"], w["helium"], w["rates"], w["counting"])
        if w["counting"] == "envelope":
            print(*h, {q: (v and v["fraction"]) for q, v in w["inputs"].items()}, "old", w["old_singlet_q205_nacre"])
        else:
            print(*h, w["he"], "pass", [q for q, v in w["inputs"].items() if v["passes"]], "1s", [q for q, v in w["inputs"].items() if v["passes_within_1sigma"]],
                  "pulls", [(v["pull_He"], v["pull_DH"]) for v in w["inputs"].values()])
