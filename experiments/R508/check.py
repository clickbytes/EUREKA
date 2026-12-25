"""R508 check of R507: the R500 small network on the central cases, and tests of R507's printed claims.
Pure Python, repository files only, 4 processes, about 30 s. Run: python3 experiments/R508/check.py"""
import json, os, sys
from math import exp, log, hypot
from multiprocessing import Pool
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "..", "R507"))
from analyze import lag, CONST, PAIR

# the R500 network without the R500 tests that follow it
G = {"__file__": os.path.join(H, "..", "R500", "check.py"), "__name__": "r500"}
exec(open(G["__file__"]).read().split("# ---- checks")[0], G)
R = json.load(open(os.path.join(H, "..", "R507", "results.json")))
ST, RUNS, A = R["standard"], R["runs"], R["analysis"]
QS = dict(q171=1.71, q187=1.87, q205=2.05, q249=2.49)
CASES = ["-0.01", "-0.005", "0.005", "0.01", "0.92", "1.16"]     # constant shifts; C of a frozen 1 %
TAB = {C: G["ratio_table"](float(C)) for C in ("0.92", "1.16")}

def job(k):
    if k == "std": return k, G["run"](n2=1500)
    n, he, q, c = k
    kd, ka = PAIR[n]
    K = dict(d=kd)
    if he:
        K.update(t=.12 * ka + 1.41 * kd, h=.12 * ka + 1.41 * kd, a=.037 * ka + .74 * kd)
    u = G["history"](TAB[c], .01) if c in TAB else float(c)
    return k, G["run"](u=u, K=K, me_w=True, me_p=True, gf=True, qs=QS[q], np_mode=("Ba", ka), n1=150, n2=1500)

def prym(n, he, q, c, r):
    """R507 value (Yp, D/H); +-1 % constant shifts interpolated as in analyze.py"""
    if c in TAB:
        return RUNS["c0:%s:0.01|%s%d|%s|%s" % (c, n, he, q, r)]
    w = lag(CONST, float(c))
    return [exp(sum(wi * log(ST[r][m] if d == 0 else RUNS["const:%g|%s%d|%s|%s" % (d, n, he, q, r)][j])
                    for wi, d in zip(w, CONST))) for j, m in enumerate(("Yp", "DH"))]

def pulls(yp, dh, r, helium):
    o, s = R["obs"]["Yp"][helium]
    return (yp - o) / hypot(s, ST["primat"]["sig"]["Yp"]), (dh - 2.513) / hypot(.028, ST[r]["sig"]["DH"])

def fits(p): return all(abs(x) <= 1.96 for x in p)

def main():
    keys = ["std"] + [(n, he, q, c) for n in PAIR for he in (0, 1) for q in QS for c in CASES]
    with Pool(4) as pool:
        out = dict(pool.map(job, keys))
    S = out["std"]
    worst, npass = [0, 0], 0
    for k in keys[1:]:
        n, he, q, c = k
        for r in ("primat", "nacre"):
            own = (out[k]["Yp"] / S["Yp"], out[k]["DH"] / S["DH"])
            v = prym(n, he, q, c, r)
            for j, m in enumerate(("Yp", "DH")):
                worst[j] = max(worst[j], abs(own[j] / (v[j] / ST[r][m]) - 1))
            if c in TAB:
                npass += sum(fits(pulls(ST[r]["Yp"] * own[0], ST[r]["DH"] * own[1], r, h)) for h in R["obs"]["Yp"])
    print("R500 against R507, largest ratio difference: Yp %.4f %%, D/H %.2f %%" % (100 * worst[0], 100 * worst[1]))
    assert worst[0] < 1e-3 and worst[1] < 8e-3
    assert npass == 0
    print("frozen 1 %, c = 0, central response, fixed Omega_b h^2: no case fits (R500 network)")

    # R507 tables: no 1 % entry passes; the fail test of its plan
    rows = [x for x in A["quadratic"] if x["counting"] in PAIR]
    assert not any(v["passes"] for x in rows if x["shift_pct"] == 1 for v in x["inputs"].values())
    central = [x for x in A["constant_shift"] if x["response"] == "central" and x["as_exponent"] == 2]
    def get(n, he, r, h):
        return [x for x in central if (x["counting"], x["he"], x["rates"], x["helium"]) == (n, he, r, h)][0]["ranges_pct"]
    for r in ("primat", "nacre"):
        w = [sum(b - a for a, b in get(n, 0, r, "LBT2026")["joint"]["any_input"]) for n in ("W", "KSW")]
        print("width ratio KSW/W, %s: %.2f" % (r, w[1] / w[0]))
        assert 1.40 < w[1] / w[0] < 1.47
    he_move = max(abs(a - b) for x in central if x["he"] == 0 for k in ("joint", "He", "DH") for s in ("any_input", "all_inputs")
                  for p, q in zip(x["ranges_pct"][k][s], get(x["counting"], 1, x["rates"], x["helium"])[k][s])
                  for a, b in zip(p, q))
    print("He responses move edges by at most %.3f" % he_move)
    assert he_move <= .06
    # MUST: "helium-limited edges move by at most 0.02" with the |a_s| exponent is not true
    move = 0
    for x in A["constant_shift"]:
        if x["response"] == "central" and x["as_exponent"] != 2 and x["he"] == 0:
            base = get(x["counting"], 0, x["rates"], x["helium"])["He"]["any_input"]
            move = max([move] + [abs(a - b) for p, q in zip(x["ranges_pct"]["He"]["any_input"], base) for a, b in zip(p, q)])
    print("helium edges move with the exponent by up to %.3f (R507 says 0.02)" % move)
    assert .03 < move < .05

    # MUST: Omega_b h^2 following m_e (slope 0.6 to 1.0, R500 review-data) on R507's own runs
    for slope in (0, .6, 1.0):
        found = []
        for n in PAIR:
            for c, C in (("c0", "0.92"), ("c0", "1.16"), ("c27", "0.68"), ("c27", "0.92")):
                for q in QS:
                    for r in ("primat", "nacre"):
                        y, d = RUNS["%s:%s:0.01|%s0|%s|%s" % (c, C, n, q, r)]
                        f = 1 + .01 * slope
                        y, d = y * f**ST[r]["dlnYp_dlnombh2"], d * f**ST[r]["dlnDH_dlnombh2"]
                        for h in R["obs"]["Yp"]:
                            p = pulls(y, d, r, h)
                            if fits(p):
                                found.append((n, c, C, q, r, h, round(p[0], 2), round(p[1], 2)))
        print("frozen 1 %%, omega_b slope %.1f: %d cases fit %s" % (slope, len(found), found))
        if slope == 0: assert not found
        if slope == 1.0: assert ("KSW", "c0", "0.92", "q171", "nacre", "PDG2025") in [f[:6] for f in found]
    print("PASS R508")

if __name__ == "__main__":
    main()
