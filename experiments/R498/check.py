"""R498 check. Pure Python, reads only results.json beside it.
1. Stored standard values against the values printed in PRyMordial's own demo notebook.
2. Pulls recomputed from the stored abundances; the statements in NOTES.md checked against them.
3. An independent rough estimate of Yp (Born n<->p rates, freeze-out plus decay, bottleneck taken
   proportional to B_D) and of d ln Yp / d ln v, against the stored code results."""
import json, os
from math import exp, log, pi, sqrt, hypot

R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json")))
S, rows = R["standard"], {(r["c"], r["case"], r["q"], r["C"]): r for r in R["rows"]}
QS = ("q187", "q205", "q249")

def near(a, b, tol, what):
    assert abs(a - b) <= tol, (what, a, b)

near(S["primat"]["Yp"], 0.24688388, 2e-5, "Yp standard")
near(S["primat"]["DH"], 2.45571913, 3e-3, "D/H standard")

def pulls(key, v):
    r = rows[key]; i = r["x"].index(v)
    out = {n: (r["Yp"][i] - o) / hypot(s, S["primat"]["sig"]["Yp"]) for n, (o, s) in R["obs"]["Yp"].items()}
    for t in ("primat", "nacre"):
        o, s = R["obs"]["DH"]
        out["D_" + t] = (r["DH"][i] * S[t]["DH"] / S["primat"]["DH"] - o) / hypot(s, S[t]["sig"]["DH"])
    return out

for key, r in rows.items():                       # stored pulls agree with stored abundances
    for n, v in pulls(key, 1.0).items():
        near(v, r["pull_at_1pct"][n], 0.01, (key, n))

# verdict statements, c = 0, frozen 1 %, u(T) at C = 0.92 and 1.16
for case in ("K-4.00", "K-2.60", "K-1.39", "K-0.86", "K+0.00", "K+4.60", "FW", "CH", "LQ"):
    for q in QS:
        for C in ("0.92", "1.16"):
            p = pulls(("c0", case, q, C), 1.0)
            for helium in ("LBT2026",):
                for d in ("D_primat", "D_nacre"):
                    assert not (abs(p[helium]) <= 1.96 and abs(p[d]) <= 1.96), ("1 % passes both", case, q, C, helium, d)
            if case not in ("K+4.60", "LQ"):
                assert p["LBT2026"] < -1.96, ("helium LBT", case, q, C, p["LBT2026"])
            else:
                assert p["D_primat"] < -1.96 and p["D_nacre"] < -1.96, ("deuterium", case, q, C)
# frozen 0.3 % at C = 0.3 passes LBT helium and D (NACRE II) for the middle group of K_D
for case in ("K-1.39", "K-0.86", "K+0.00", "FW", "CH"):
    for q in QS:
        p = pulls(("c0", case, q, "0.3"), 0.3)
        assert abs(p["LBT2026"]) <= 1.96 and abs(p["D_nacre"]) <= 1.96, (case, q, p)

# after review (R500)
A = R["after_review"]
RUN = {(t[0], t[1], t[2], t[3], t[4]): t[5:] for t in A["runs"]}

def passes(key, helium, j):
    y, *dh = RUN[key]
    o, s = A["helium"][helium]
    rates = ("primat", "nacre")[j]
    return (abs(y - o) <= 1.96 * hypot(s, S["primat"]["sig"]["Yp"])
            and abs(dh[j] - A["DH"][0]) <= 1.96 * hypot(A["DH"][1], S[rates]["sig"]["DH"]))

Q = {0.01: ("q171", "q187", "q205", "q249"), 0.005: QS}
KD1 = (-4.0, -2.6, -1.39, -0.86, 0.0, 0.3, 0.6, 1.0, 1.25, 1.5, 2.0, 4.6)
CELLS = (("c0", 0.92), ("c0", 1.16), ("c27", 0.68), ("c27", 0.92))
assert sum(k[2] == 1.0 for k in RUN) == 4 * 15 * 4            # 15 cases x 4 inputs x 4 (c, C), both rate sets
lbt1 = [(k, j) for k in RUN for j in (0, 1) if k[2] == 1.0 and passes(k, "LBT2026", j)]
assert {(k[0], k[1]) for k, j in lbt1} == set(CELLS), lbt1      # LBT windows in all four cells ...
assert {k[4] for k, j in lbt1} <= {"q171", "q187"}, lbt1        # ... only with the two lowest inputs
assert all(k[0] == "c27" for k, j in lbt1 if j == 0), lbt1      # PRIMAT: none for c = 0
assert not [k for k, j in lbt1 if k[3] in ("FW", "CH", "LQ")], lbt1
pdg = {k for k in RUN for j in (0, 1) if k[2] == 1.0 and k[3] in ("FW", "CH", "LQ") and passes(k, "PDG2025", j)}
assert pdg and all(k[3] == "CH" and k[4] == "q171" for k in pdg), pdg
for w in A["windows"]:                            # windows agree with the computed scan points
    if w["helium"] == "DH_only":
        continue
    j = ("primat", "nacre").index(w["rates"])
    one = w["shift_pct"] == 1.0
    for kd in KD1 if one else (-4.0, -2.6, -1.39, -0.86, 0.0, 0.3, 0.6, 1.0, 2.0, 4.6):
        for q in Q[0.01 if one else 0.005]:
            if any(abs(kd - e) <= 0.01 for iv in w["per_input"][q] for e in iv):
                continue                          # within the rounding of an edge
            inside = any(a <= kd <= b for a, b in w["per_input"][q])
            assert inside == passes((w["c"], w["C"], w["shift_pct"], "K%+.2f" % kd, q), w["helium"], j), (w, kd, q)
    if not one:
        assert w["some_input"], ("0.5 % window", w)

# independent estimate
ME0, Q0 = 0.510999, 1.293333
MPL, SEC = 1.22089e22, 6.582119569e-22

def occ(x):
    return 0.0 if x > 500 else 1 / (exp(x) + 1)

def plasma(T, me):
    """energy density and entropy of photons and e+-"""
    rho = 2 * pi**2 / 30 * T**4; p = rho / 3
    for i in range(1, 150):
        k = i * 0.2; E = sqrt(k * k + (me / T)**2); w = 4 / (2 * pi**2) * k * k * occ(E) * 0.2 * T**4
        rho += w * E; p += w * k * k / (3 * E)
    return rho, (rho + p) / T

def rates(T, Tnu, me, Q):
    a = b = 0.0
    h = max(T, me) * 0.12
    for i in range(1, 260):
        pe = (i - 0.5) * h; E = sqrt(pe * pe + me * me); w = pe * pe * h
        fe = occ(E / T); fm = 1 - fe
        En = E - Q;  a += w * En * En * occ(En / Tnu) * fm
        En = -E - Q; a += w * En * En * occ(En / Tnu) * fe
        En = E + Q;  b += w * En * En * occ(En / Tnu) * fm
        En = -E + Q; b += w * En * En * occ(En / Tnu) * fe
    return a, b

def yp(dv=0.0, KD=0.0, qslope=2.05, N=400):
    me, Q = ME0 * (1 + dv), Q0 + qslope * dv
    h = (Q0 - ME0) / 2000
    f0 = sum(sqrt((ME0 + (i + .5) * h)**2 - ME0**2) * (ME0 + (i + .5) * h) * (Q0 - ME0 - (i + .5) * h)**2 * h
             for i in range(2000))
    norm = (1 + dv)**-4 / (878.4 * f0)            # G_F^2 ~ v^-4, lifetime follows from the integrals
    Tnuc = 0.073 * (1 + KD * dv)                  # bottleneck taken proportional to B_D
    s2 = plasma(2.0, me)[1] / 8
    def tnu(T, s):
        return T if T >= 2.0 else T * (s / T**3 / s2)**(1 / 3)
    a, b = rates(10.0, 10.0, me, Q); X = b / (a + b)
    ratio = (Tnuc / 10.0)**(1 / N)
    T1, s1 = 10.0, plasma(10.0, me)[1]
    for i in range(N):
        T2 = 10 * ratio**(i + 1); s_2 = plasma(T2, me)[1]; Tm = sqrt(T1 * T2)
        rho, sm = plasma(Tm, me)
        dlna = -log(T2) - log(s_2 / T2**3) / 3 + log(T1) + log(s1 / T1**3) / 3
        H = sqrt(8 * pi / 3 * (rho + 6 * 7 / 8 * pi**2 / 30 * tnu(Tm, sm)**4)) / MPL / SEC
        a, b = rates(Tm, tnu(Tm, sm), me, Q); a *= norm; b *= norm
        eq = b / (a + b); X = eq + (X - eq) * exp(-(a + b) * dlna / H)
        T1, s1 = T2, s_2
    return 2 * X

def slope(**kw):
    return log(yp(0.01, **kw) / yp(-0.01, **kw)) / log(1.01 / 0.99)

y0 = yp()
near(y0, S["primat"]["Yp"], 0.006, "rough Yp")
for kd in (0.0, -4.0, 4.6):
    got, code = slope(KD=kd), R["scan_slopes"]["K%+.2f|q205" % kd]["Yp"]
    near(got, code, 0.6, ("rough slope", kd))
    print("d ln Yp / d ln v, K_D = %+.2f: estimate %+.2f, code %+.2f" % (kd, got, code))
print("rough Yp %.4f, code %.4f" % (y0, S["primat"]["Yp"]))
print("PASS R498")
