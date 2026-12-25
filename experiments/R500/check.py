"""R500 part A: independent recomputation of R498 by a small network (n p d t He3 He4), pure Python.

Own background (photons, e+-, decoupled neutrinos, entropy conserved with a changing electron mass),
own n <-> p integrals (Born plus Fermi factor, normalised to the lifetime once), analytic rate fits
(Smith, Kawano, Malaney 1993 and Caughlan-Fowler forms, typed from memory) with detailed balance.
Absolute values differ from PRyMordial (Yp -0.6 %, D/H +7 %); only ratios to the standard run are used.
Reads R498/results.json (values under review) and imports R486 (only to compare u(T)). About 40 s."""
import json, os, sys
from math import exp, log, pi, sqrt, hypot
from bisect import bisect_left
ME0, Q0, TAU = 0.510999, 1.293333, 878.4
MN, MPL, HBAR = 938.9, 1.22089e22, 6.582119569e-22
MEV3_CM3 = (1 / 1.973269804e-11)**3
ETA = 273.9e-10 * 0.02230
B = dict(d=2.2246, t=8.482, h=7.718, a=28.296)
NK = [(k * 0.25, ) for k in range(1, 121)]

def occ(x):
    if x > 500: return 0.0
    if x < -500: return 1.0
    return 1.0 / (exp(x) + 1.0)

def plasma(T, me):
    """rho and s of photons and e+-"""
    rho = pi * pi / 15 * T**4; p = rho / 3
    x = me / T; t4 = T**4 * 4 / (2 * pi * pi) * 0.25
    for (k,) in NK:
        E = sqrt(k * k + x * x)
        if E > 40: break
        w = t4 * k * k / (exp(E) + 1)
        rho += w * E; p += w * k * k / (3 * E)
    return rho, (rho + p) / T

def fermi(E, me):
    b = sqrt(1 - (me / E)**2); y = 2 * pi / 137.036 / b
    return y / (1 - exp(-y))

def weak(T, Tnu, me, Q, coul=True, n=200):
    """n->p and p->n integrals in MeV^5"""
    a = b = 0.0
    pmax = Q + 22 * T + 1.0
    h = pmax / n
    for i in range(n):
        pe = (i + 0.5) * h; E = sqrt(pe * pe + me * me); w = pe * pe * h
        F = fermi(E, me) if coul else 1.0
        fe = occ(E / T); fm = 1 - fe
        En = E - Q;  g = occ(En / Tnu); a += F * w * En * En * g * fm;  b += F * w * En * En * (1 - g) * fe
        En = -E - Q; a += w * En * En * occ(En / Tnu) * fe
        b += w * En * En * (1 - occ(En / Tnu)) * fm
    return a, b

def fdecay(me, Q, coul=True, n=4000):
    pm = sqrt(Q * Q - me * me); h = pm / n; s = 0.0
    for i in range(n):
        pe = (i + 0.5) * h; E = sqrt(pe * pe + me * me)
        s += (fermi(E, me) if coul else 1.0) * pe * pe * (Q - E)**2 * h
    return s

def sv(T9):
    r = T9**(1 / 3); r2 = r * r; T43 = T9 * r; T53 = T9 * r2; g = T9**(-2 / 3)
    return (
        4.742e4 * (1 - .8504 * sqrt(T9) + .4895 * T9 - .09623 * T9**1.5 + 8.471e-3 * T9**2 - 2.80e-4 * T9**2.5),
        2.65e3 * g * exp(-3.720 / r) * (1 + .112 * r + 1.99 * r2 + 1.56 * T9 + .162 * T43 + .324 * T53),
        3.95e8 * g * exp(-4.259 / r) * (1 + .098 * r + .765 * r2 + .525 * T9 + 9.61e-3 * T43 + .0167 * T53),
        4.17e8 * g * exp(-4.258 / r) * (1 + .098 * r + .518 * r2 + .355 * T9 - .010 * T43 - .018 * T53),
        7.21e8 * (1 - .508 * sqrt(T9) + .228 * T9),
        1.063e11 * g * exp(-4.559 / r - (T9 / .0754)**2) * (1 + .092 * r - .375 * r2 - .242 * T9 + 33.82 * T43 + 55.42 * T53)
        + 8.047e8 * g * exp(-.4857 / T9),
        5.021e10 * g * exp(-7.144 / r - (T9 / .270)**2) * (1 + .058 * r + .603 * r2 + .245 * T9 + 6.97 * T43 + 7.19 * T53)
        + 5.212e8 / sqrt(T9) * exp(-1.762 / T9),
        2.20e4 * g * exp(-3.869 / r) * (1 + .108 * r + 1.68 * r2 + 1.26 * T9 + .551 * T43 + 1.06 * T53),
        6.62 * (1 + 905 * T9))

N, P, D, H3, HE3, HE4 = range(6)
NAMES = ["npdg", "dpg", "ddn", "ddp", "he3np", "tdn", "he3dp", "tpg", "he3ng"]
# reactants, products, (reverse constant, T9 power, Q/k in GK), binding change (products - reactants)
REAC = [((N, P), (D,), (4.71e9, 1.5, 25.82), ("d",)),
        ((D, P), (HE3,), (1.63e10, 1.5, 63.75), ("h", "-d")),
        ((D, D), (HE3, N), (1.73, 0, 37.94), ("h", "-d", "-d")),
        ((D, D), (H3, P), (1.73, 0, 46.80), ("t", "-d", "-d")),
        ((HE3, N), (H3, P), (1.002, 0, 8.864), ("t", "-h")),
        ((H3, D), (HE4, N), (5.54, 0, 204.1), ("a", "-t", "-d")),
        ((HE3, D), (HE4, P), (5.55, 0, 213.0), ("a", "-h", "-d")),
        ((H3, P), (HE4,), (2.59e10, 1.5, 229.9), ("a", "-t")),
        ((HE3, N), (HE4,), (2.61e10, 1.5, 238.8), ("a", "-h"))]

def solve(A, b):
    n = len(b)
    for i in range(n):
        piv = max(range(i, n), key=lambda r: abs(A[r][i]))
        A[i], A[piv] = A[piv], A[i]; b[i], b[piv] = b[piv], b[i]
        inv = 1.0 / A[i][i]
        for r in range(i + 1, n):
            f = A[r][i] * inv
            if f:
                Ar, Ai = A[r], A[i]
                for c in range(i, n): Ar[c] -= f * Ai[c]
                b[r] -= f * b[i]
    for i in range(n - 1, -1, -1):
        s = b[i]
        for c in range(i + 1, n): s -= A[i][c] * b[c]
        b[i] = s / A[i][i]
    return b

def run(u=0.0, qs=0.0, me_w=False, me_p=False, gf=False, K=None, np_mode=("Ba", 0.0), slopes=None,
        hold_tau=False, coul=True, rscale=None, cG=0.0, n1=150, n2=600, T_net=0.6, eta=ETA,
        qrev=True, lam=0.0):
    """u: number or function of T in MeV.  K: dict of d ln B / d u.  cG: d ln G_N = 2 cG u (expansion)."""
    uf = u if callable(u) else (lambda T: u)
    K = K or {}; slopes = slopes or {}; rscale = rscale or {}
    f0 = fdecay(ME0, Q0, coul)
    K0 = 1.0 / (TAU * f0)
    def pars(T):
        v = uf(T)
        return v, ME0 * (1 + v if me_w else 1), Q0 + qs * v, (1 + v if gf else 1)**-4
    def mep(T): return ME0 * (1 + uf(T) if me_p else 1)
    s2 = plasma(2.0, mep(2.0))[1] / 8
    def back(T):
        rho, s = plasma(T, mep(T))
        r = s / T**3
        Tnu = T * (r / (s2 * 1.0))**(1 / 3) if T < 2.0 else T
        rho += 3.044 * 7 / 4 * pi * pi / 30 * Tnu**4
        H = sqrt(8 * pi / 3 * rho * (1 + uf(T))**(2 * cG)) / MPL / HBAR
        nb = eta * 2 * 1.2020569 / pi**2 * T**3 * r / (4 * pi * pi / 45)
        return r, Tnu, H, nb
    def wk(T, Tnu):
        v, me, Q, G = pars(T)
        a, b = weak(T, Tnu, me, Q, coul)
        norm = K0 * G
        if hold_tau:
            norm = 1.0 / (TAU * fdecay(me, Q, coul, 600))
        return a * norm, b * norm
    # phase 1: n/p only
    T1 = 10.0; r1 = back(T1)[0]
    a, b = wk(T1, T1); X = b / (a + b)
    q = (T_net / T1)**(1.0 / n1)
    for i in range(n1):
        T2 = 10.0 * q**(i + 1); r2 = back(T2)[0]; Tm = sqrt(T1 * T2)
        r, Tnu, H, nb = back(Tm)
        dlna = -log(T2 / T1) - log(r2 / r1) / 3
        a, b = wk(Tm, Tnu); eq = b / (a + b)
        X = eq + (X - eq) * exp(-(a + b) * dlna / H)
        T1, r1 = T2, r2
    # phase 2
    Tm = T_net; v = uf(Tm); nb = back(Tm)[3]
    Bd = B["d"] * (1 + (K.get("d", 0) * v if qrev else 0))
    Y = [X, 1 - X, 0, 0, 0, 0]
    Y[D] = 0.75 * (4 * pi / (MN * Tm))**1.5 * nb * X * (1 - X) * exp(Bd / Tm)
    Y[N] -= Y[D]; Y[P] -= Y[D]
    T_end = 0.005; q = (T_end / T_net)**(1.0 / n2)
    for i in range(n2):
        T2 = T_net * q**(i + 1); r2 = back(T2)[0]; Tm = sqrt(T1 * T2)
        r, Tnu, H, nb = back(Tm)
        dlna = -log(T2 / T1) - log(r2 / r1) / 3
        h = dlna / H
        v = uf(Tm); T9 = Tm / 0.08617333
        nbm = nb * MEV3_CM3 / 6.02214076e23          # mol / cm^3
        rates = sv(T9)
        lst = []
        for j, (re, pr, (Cr, pw, Qg), bq) in enumerate(REAC):
            name = NAMES[j]
            fac = 1.0 + slopes.get(name, 0.0) * v
            if name == "npdg":
                kind, val = np_mode
                fac = 1 + val * v if kind == "lin" else (1 + K.get("d", 0) * v)**2.5 * (1 + val * v)**2
            fac *= rscale.get(name, 1.0) * (1 + lam * v)
            dQ = 0.0
            for x in bq:
                sg, k = (-1, x[1:]) if x[0] == "-" else (1, x)
                dQ += sg * B[k] * K.get(k, 0.0) * v
            fw = rates[j] * fac
            bw = Cr * T9**pw * exp(-Qg / T9 - (dQ / Tm if qrev else 0.0)) * fw
            cf = fw * nbm * (0.5 if re[0] == re[-1] and len(re) == 2 else 1.0)
            cb = bw * (nbm if len(pr) == 2 else 1.0)
            lst.append((re, pr, cf, cb))
        wa, wb = wk(Tm, Tnu)
        def F(y):
            f = [0.0] * 6
            f[N] = wb * y[P] - wa * y[N]; f[P] = -f[N]
            for re, pr, cf, cb in lst:
                R = cf * y[re[0]] * (y[re[1]] if len(re) == 2 else 1) - cb * y[pr[0]] * (y[pr[1]] if len(pr) == 2 else 1)
                for s in re: f[s] -= R
                for s in pr: f[s] += R
            return f
        J = [[0.0] * 6 for _ in range(6)]
        J[N][N] -= wa; J[N][P] += wb; J[P][N] += wa; J[P][P] -= wb
        for re, pr, cf, cb in lst:
            d = []
            if len(re) == 2: d += [(re[0], cf * Y[re[1]]), (re[1], cf * Y[re[0]])]
            else: d += [(re[0], cf)]
            if len(pr) == 2: d += [(pr[0], -cb * Y[pr[1]]), (pr[1], -cb * Y[pr[0]])]
            else: d += [(pr[0], -cb)]
            for c, val in d:
                for s in re: J[s][c] -= val
                for s in pr: J[s][c] += val
        g = 1 + 1 / sqrt(2)
        M = [[(1.0 if r_ == c else 0.0) - g * h * J[r_][c] for c in range(6)] for r_ in range(6)]
        k1 = solve([row[:] for row in M], F(Y))
        f2 = F([Y[s] + h * k1[s] for s in range(6)])
        k2 = solve(M, [f2[s] - 2 * k1[s] for s in range(6)])
        Y = [Y[s] + h * (1.5 * k1[s] + 0.5 * k2[s]) for s in range(6)]
        T1, r1 = T2, r2
    return dict(Yp=4 * Y[HE4], DH=(Y[D] / Y[P]) * 1e5, He3=(Y[HE3] + Y[H3]) / Y[P] * 1e5,
                sumA=Y[N] + Y[P] + 2 * Y[D] + 3 * (Y[H3] + Y[HE3]) + 4 * Y[HE4],
                tau=1.0 / (K0 * (1 + uf(0.005) if gf else 1)**-4 * fdecay(ME0 * (1 + uf(0.005) if me_w else 1), Q0 + qs * uf(0.005), coul)) if not hold_tau else TAU)


# ---- u(T)/u(frozen), own solution of the field equation through e+- annihilation ------------------------
def ratio_table(C):
    def sig(T):
        rho, s = plasma(T, ME0)
        re = rho - pi * pi / 15 * T**4
        return (4 * rho - 3 * T * s) / T**4, re / T**4, s / T**3       # (rho - 3p)_e, rho_e, s
    s2 = sig(2.0)[2]
    def Sig(T):
        tr, re, s = sig(T)
        tnu = 1.0 if T > 2 else (s / s2)**(1 / 3)
        return tr / (pi * pi / 15 + re + 7 / 4 * pi * pi / 30 * 3 * tnu**4), s
    n = 900; y, p = 1.0, 0.0
    T1 = 30.0; S1, s1 = Sig(T1); q = (0.005 / 30)**(1 / n); tab = [(T1, 1.0)]
    for i in range(n):
        T2 = 30 * q**(i + 1); S2, s_2 = Sig(T2); Sm = 0.5 * (S1 + S2)
        h = -log(T2 / T1) - log(s_2 / s1) / 3
        def rhs(y, p): return p, -(1 + Sm / 2) * p - 3 * C * Sm * y
        a = rhs(y, p); b = rhs(y + h / 2 * a[0], p + h / 2 * a[1])
        y, p = y + h * b[0], p + h * b[1]
        tab.append((T2, y)); T1, S1, s1 = T2, S2, s_2
    fin = y + p
    return [(T, (v / fin)**2) for T, v in reversed(tab)]

def history(tab, u0):
    lx = [log(t) for t, _ in tab]; ys = [v for _, v in tab]
    def u(T):
        x = log(T)
        if x <= lx[0]: return u0
        i = bisect_left(lx, x)
        if i >= len(lx): return u0 * ys[-1]
        w = (x - lx[i - 1]) / (lx[i] - lx[i - 1])
        return u0 * (ys[i - 1] + w * (ys[i] - ys[i - 1]))
    return u


# ---- checks ----------------------------------------------------------------------------------------------
HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(HERE, "..", "R498", "results.json")))
STD = R["standard"]
sys.path.insert(0, os.path.join(HERE, "..", "R486"))
from quadratic_medium import annihilation_ratio

GRID = dict(n1=150, n2=1500)
ALL = dict(me_w=True, me_p=True, gf=True, qs=2.05)
S0 = run(**GRID)

def near(a, b, tol, what):
    assert abs(a - b) <= tol, (what, a, b)

def slope(d=0.01, **kw):
    p, m = run(u=d, **GRID, **kw), run(u=-d, **GRID, **kw)
    dl = log((1 + d) / (1 - d))
    return log(p["Yp"] / m["Yp"]) / dl, log(p["DH"] / m["DH"]) / dl, log(p["tau"] / m["tau"]) / dl

def pulls(u, **kw):
    """R498 standard value times own ratio to own standard; LBT helium, D/H with both rate sets."""
    r = run(u=u, **GRID, **kw)
    yp = STD["primat"]["Yp"] * r["Yp"] / S0["Yp"]
    out = dict(He=(yp - 0.2458) / hypot(0.0013, STD["primat"]["sig"]["Yp"]))
    for t, n in (("primat", "Dp"), ("nacre", "Dn")):
        dh = STD[t]["DH"] * r["DH"] / S0["DH"]
        out[n] = (dh - 2.513) / hypot(0.028, STD[t]["sig"]["DH"])
    return out

def both(p, d="Dn"):
    return abs(p["He"]) <= 1.96 and abs(p[d]) <= 1.96

print("standard: Yp %.5f, D/H %.3f" % (S0["Yp"], S0["DH"]))
near(S0["Yp"], 0.2455, 3e-4, "Yp"); near(S0["DH"], 2.63, 0.02, "D/H"); near(S0["sumA"], 1, 1e-9, "baryons")

# 1. constant-shift slopes
y, d, t = slope(**ALL)
print("weak inputs: Yp %+.2f, D/H %+.2f, lifetime %+.2f (R498 -1.76, -0.84, -4.8)" % (y, d, t))
near(y, -1.76, 0.05, "weak Yp"); near(d, -0.84, 0.06, "weak D"); near(t, -4.8, 0.05, "tau")
for k in (-4.0, -1.39, 0.0, 4.6):
    y, d, _ = slope(K=dict(d=k), **ALL)
    ref = R["scan_slopes"]["K%+.2f|q205" % k]
    print("K_D %+.2f: Yp %+.2f (R498 %+.2f), D/H %+.2f (R498 %+.2f)" % (k, y, ref["Yp"], d, ref["DH"]))
    near(y, ref["Yp"], 0.08, ("Yp", k)); near(d, ref["DH"], 1.0, ("DH", k))

# Meyer and Meissner's inputs: me, G_F, Q = 1.87, B_D +5.78 per ln v, other rates ~ Lambda^0.25
MM = dict(me_w=True, me_p=True, gf=True, qs=1.87, K=dict(d=5.78), np_mode=("Ba", 7.69), lam=0.25)
low = dict(MM, np_mode=("lin", 0.25))
for name, spec in (("full", MM), ("n+p scaled as Lambda", low)):
    new = slope(d=0.002, **spec); old = slope(d=0.002, qrev=False, **spec)
    print("Meyer-Meissner %s: new B_D in reverse rate Yp %+.2f D/H %+.1f; old B_D kept Yp %+.2f D/H %+.1f"
          % (name, new[0], new[1], old[0], old[1]))
    assert new[0] > 2.3 and -1.45 < old[0] < -1.05     # printed -1.20
    if spec is low:
        assert -1.3 < old[1] < -0.8 and new[1] < -15   # their Table 1 implies about -1.0

# 2. u(T)
tabs = {}
for C in (0.3, 0.92, 1.16):
    tabs[C] = ratio_table(C)
    ref = annihilation_ratio(0.0, C, (1.0, 0.07))
    own = [history(tabs[C], 1.0)(T) for T in (1.0, 0.07)]
    print("C = %g: u(1 MeV)/u0 = %.2f, u(0.07 MeV)/u0 = %.2f" % (C, *own))
    for a, b in zip(own, ref):
        near(a, b, 0.02, ("ratio", C))

# 3. frozen 1 %
for k in (-4.0, -1.39, 0.0, 4.6):
    for C in (0.92, 1.16):
        p = pulls(history(tabs[C], 0.01), K=dict(d=k), **ALL)
        print("1 %%, C %.2f, K_D %+.2f: He %+.1f, D/H %+.1f / %+.1f" % (C, k, p["He"], p["Dp"], p["Dn"]))
        assert not both(p) and not both(p, "Dp")
        ref = [r for r in R["rows"] if (r["c"], r["case"], r["q"], r["C"]) == ("c0", "K%+.2f" % k, "q205", str(C))][0]
        near(p["He"], ref["pull_at_1pct"]["LBT2026"], 0.5, ("He", k, C))
        near(p["Dn"], ref["pull_at_1pct"]["D_nacre"], 0.3, ("Dn", k, C))
# the gap R498 did not scan
for k, q, C in ((1.0, 1.71, 0.92), (1.0, 1.71, 1.16), (1.25, 1.71, 0.92)):
    p = pulls(history(tabs[C], 0.01), K=dict(d=k), **dict(ALL, qs=q))
    print("1 %%, C %.2f, K_D %+.2f, Q slope %.2f: He %+.2f, D/H (NACRE II) %+.2f  passes both" % (C, k, q, p["He"], p["Dn"]))
    assert both(p) and not both(p, "Dp")
p = pulls(history(tabs[0.92], 0.01), K=dict(d=1.25), **dict(ALL, qs=1.87))
print("1 %%, C 0.92, K_D +1.25, Q slope 1.87: He %+.2f, D/H %+.2f (marginal)" % (p["He"], p["Dn"]))
assert 1.7 < abs(p["He"]) < 2.2 and 1.8 < abs(p["Dn"]) < 2.2

# 0.3 %
for k in (-1.39, 0.0, 4.6):
    p = pulls(history(tabs[0.3], 0.003), K=dict(d=k), **ALL)
    print("0.3 %%, C 0.3, K_D %+.2f: He %+.2f, D/H (NACRE II) %+.2f" % (k, p["He"], p["Dn"]))
    assert both(p)
print("PASS R500")
