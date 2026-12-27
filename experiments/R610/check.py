#!/usr/bin/env python3
"""R610: d ln Y_p and d ln(D/H) versus d ln v. Pure Python, no network, no reaction network."""
import math
import sys

# ---- inputs -----------------------------------------------------------------
Q0 = 1.2933            # MeV, n-p mass difference
ME0 = 0.51100          # MeV
BD0 = 2.2246           # MeV
TAU0 = 878.4           # s, neutron lifetime
ETA = 6.1e-10          # baryon-to-photon ratio
MN = 938.92            # MeV
MPL = 1.22089e22       # MeV, Planck mass
HBAR = 6.582119569e-22 # MeV s
YP_CAL = 0.247
QQ = (1.71, 1.87, 2.05, 2.49)   # MeV, quark-mass part of Q (given)

# Dent, Stern, Wetterich, arXiv:0705.0696v2, Table 1: d ln Y / d ln X at fixed tau_n
C = {  # X: (D/H, He4)
    "tau": (0.41, 0.73),
    "me": (-0.16, -0.71),
    "QN": (0.83, 1.55),
    "mN": (3.5, -0.07),
    "BD": (-2.8, 0.68),
}
# same paper, Table 4 and sect. 4.2: neutron lifetime responses
DTAU_GF_V = 4.0                  # d ln tau / d ln v through G_F
DTAU_ME = 1.52                   # d ln tau / d ln m_e
DTAU_Q = -10.4 / 1.59            # d ln tau / d ln Q  (delta_q column / QN entry)
SIGMA = 0.048                    # d ln m_N / d ln m_q (light quarks), Table 4
# eq. (8): alternative BD entries with sigma ~ 1/B_D in D-burning rates
BD_ALT = (-1.5, 0.66)

# ---- quadrature -------------------------------------------------------------
def gauss_legendre(n):
    out = []
    for i in range(1, n + 1):
        x = math.cos(math.pi * (i - 0.25) / (n + 0.5))
        for _ in range(60):
            p0, p1 = 1.0, x
            for k in range(2, n + 1):
                p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1)
            dx = p1 / dp
            x -= dx
            if abs(dx) < 1e-15:
                break
        out.append((x, 2.0 / ((1 - x * x) * dp * dp)))
    return out

GL = gauss_legendre(40)

def quad(f, a, b):
    h, m = 0.5 * (b - a), 0.5 * (b + a)
    return h * sum(w * f(m + h * x) for x, w in GL)

def fd(x):
    return 0.0 if x > 500 else 1.0 / (math.exp(x) + 1.0)

# ---- semi-analytic helium ---------------------------------------------------
def f0(Q, me):
    """free-decay phase space, Born"""
    return quad(lambda t: (lambda E, p: p * p * (Q - E) ** 2)(math.sqrt(me * me + t * t), t),
                0.0, math.sqrt(Q * Q - me * me))

def rates(T, Tn, Q, me, K):
    """n->p and p->n Born rates with Pauli blocking. Integration variable: electron momentum."""
    pmax = math.sqrt((abs(Q) + 30 * T + me) ** 2 - me * me)
    pq = math.sqrt(Q * Q - me * me)

    def np_(p):      # n nu -> p e-  and  n e+ -> p nubar
        E = math.sqrt(p * p + me * me)
        a = 0.0
        if E > Q:
            Ev = E - Q
            a = Ev * Ev * fd(Ev / Tn) * (1 - fd(E / T))
        Ev = E + Q
        return p * p * (a + Ev * Ev * fd(E / T) * (1 - fd(Ev / Tn)))

    def pn(p):       # inverses
        E = math.sqrt(p * p + me * me)
        a = 0.0
        if E > Q:
            Ev = E - Q
            a = Ev * Ev * fd(E / T) * (1 - fd(Ev / Tn))
        Ev = E + Q
        return p * p * (a + Ev * Ev * fd(Ev / Tn) * (1 - fd(E / T)))

    def decay(p):
        E = math.sqrt(p * p + me * me)
        Ev = Q - E
        return p * p * Ev * Ev * (1 - fd(E / T)) * (1 - fd(Ev / Tn))

    def inv_decay(p):
        E = math.sqrt(p * p + me * me)
        Ev = Q - E
        return p * p * Ev * Ev * fd(E / T) * fd(Ev / Tn)

    lnp = quad(np_, 0, pq) + quad(np_, pq, pmax) + quad(decay, 0, pq)
    lpn = quad(pn, 0, pq) + quad(pn, pq, pmax) + quad(inv_decay, 0, pq)
    return K * lnp, K * lpn

def thermo(T, me):
    """energy density of photons+e+- and T_nu/T from entropy conservation"""
    pmax = 30 * T

    def rho(p):
        E = math.sqrt(p * p + me * me)
        return p * p * E * fd(E / T)

    def pres(p):
        E = math.sqrt(p * p + me * me)
        return p ** 4 / (3 * E) * fd(E / T)

    re = 4 / (2 * math.pi ** 2) * quad(rho, 0, pmax)
    pe = 4 / (2 * math.pi ** 2) * quad(pres, 0, pmax)
    rg = math.pi ** 2 / 15 * T ** 4
    s = (rg * 4 / 3 + re + pe) / T
    gs = s / (2 * math.pi ** 2 / 45 * T ** 3)
    return rg + re, (gs / 5.5) ** (1 / 3)

def T_bottleneck(BD, z):
    """solve n_D/n_n = z (Saha): (3/4) 2^{3/2} (2 pi/(m_N T))^{3/2} eta n_gamma e^{B/T} = z"""
    def g(T):
        n_g = 2 * 1.2020569 / math.pi ** 2 * T ** 3
        return math.log(0.75 * 2 ** 1.5 * (2 * math.pi / (MN * T)) ** 1.5 * ETA * n_g) + BD / T - math.log(z)
    a, b = 0.02, 0.3
    for _ in range(60):
        m = 0.5 * (a + b)
        a, b = (m, b) if g(m) > 0 else (a, m)
    return 0.5 * (a + b)

_cache = {}

def Xn_end(dGF=0.0, Q=Q0, me=ME0, TN=0.07, steps=220, equal_tnu=False):
    """X_n at T = TN. dGF = d ln G_F. K is fixed by today's lifetime, then scaled as G_F^2."""
    key = (dGF, Q, me, TN, steps, equal_tnu)
    if key in _cache:
        return _cache[key]
    K = math.exp(2 * dGF) / (TAU0 * f0(Q0, ME0))
    hi, lo = math.log(4.0), math.log(TN)
    T = 4.0
    _, rat = thermo(T, me)
    X = 1.0 / (1.0 + math.exp(Q / T))
    for i in range(steps):
        T2 = math.exp(hi + (lo - hi) * (i + 1) / steps)
        _, rat2 = thermo(T2, me)
        Tm = math.sqrt(T * T2)
        rho, ratm = thermo(Tm, me)
        if equal_tnu:
            rat = rat2 = ratm = 1.0
        Tn = Tm * ratm
        rho += 3 * 7 / 8 * math.pi ** 2 / 15 * Tn ** 4
        H = math.sqrt(8 * math.pi * rho / 3) / MPL / HBAR          # 1/s
        dt = math.log((T * rat) / (T2 * rat2)) / H                  # a ~ 1/T_nu
        lnp, lpn = rates(Tm, Tn, Q, me, K)
        L = lnp + lpn
        Xs = lpn / L
        X = Xs + (X - Xs) * math.exp(-L * dt)
        T, rat = T2, rat2
    _cache[key] = X
    return X

def calibrate(**kw):
    """find z such that 2 X_n(T_N(z)) = 0.247 at today's constants"""
    a, b = math.log(1e-4), math.log(1e3)
    for _ in range(22):
        m = 0.5 * (a + b)
        y = 2 * Xn_end(TN=T_bottleneck(BD0, math.exp(m)), **kw)
        # larger z -> lower T_N -> less helium
        a, b = (m, b) if y > YP_CAL else (a, m)
    return math.exp(0.5 * (a + b))

def Yp(d, KD, Qq, z, flags=("GF", "me", "Q", "BD"), qsign=1.0, **kw):
    """Y_p at v = v0 (1+d); flags choose which inputs follow v."""
    dGF = -2 * math.log1p(d) if "GF" in flags else 0.0
    me = ME0 * (1 + d) if "me" in flags else ME0
    Q = Q0 + qsign * Qq * d if "Q" in flags else Q0
    BD = BD0 * (1 + KD * d) if "BD" in flags else BD0
    return 2 * Xn_end(dGF=dGF, Q=Q, me=me, TN=T_bottleneck(BD, z), **kw)

def slope(fun, h=0.01):
    return (math.log(fun(h)) - math.log(fun(-h))) / (math.log1p(h) - math.log1p(-h))

def semi(Qq, z, flags=("GF", "me", "Q"), qsign=1.0, **kw):
    return slope(lambda d: Yp(d, 0.0, Qq, z, flags=flags, qsign=qsign, **kw))

def semi_B(z, **kw):
    return slope(lambda d: Yp(d, 1.0, 2.05, z, flags=("BD",), **kw))

# ---- table method -----------------------------------------------------------
def table(Qq, idx, gf=DTAU_GF_V, sig=SIGMA, qsign=1.0, bd=None):
    q = qsign * Qq / Q0
    dtau = gf + DTAU_ME * 1.0 + DTAU_Q * q
    A = C["tau"][idx] * dtau + C["me"][idx] + C["QN"][idx] * q + C["mN"][idx] * sig
    B = C["BD"][idx] if bd is None else bd[idx]
    return A, B

# ---- checks -----------------------------------------------------------------
fails = []

def check(name, cond, info=""):
    print(("ok   " if cond else "FAIL ") + name + (" | " + info if info else ""))
    if not cond:
        fails.append(name)

z = calibrate()
TN = T_bottleneck(BD0, z)
y0 = 2 * Xn_end(TN=TN)
check("calibration Y_p = 0.247", abs(y0 - YP_CAL) < 2e-4, f"z={z:.3g} T_N={TN:.4f} MeV Y_p={y0:.5f}")
check("bottleneck temperature in usual range", 0.05 < TN < 0.1)
lnp, lpn = rates(2.0, 2.0, Q0, ME0, 1.0)
check("detailed balance lambda_pn/lambda_np = exp(-Q/T)", abs(lpn / lnp / math.exp(-Q0 / 2.0) - 1) < 1e-6)
lnp0, _ = rates(0.005, 0.005, Q0, ME0, 1.0 / (TAU0 * f0(Q0, ME0)))
check("cold limit of n->p rate is 1/tau_n", abs(lnp0 * TAU0 - 1) < 1e-3, f"{lnp0 * TAU0:.5f}")
dq = math.log(f0(Q0 * 1.001, ME0) / f0(Q0 * 0.999, ME0)) / math.log(1.001 / 0.999)
dm = math.log(f0(Q0, ME0 * 1.001) / f0(Q0, ME0 * 0.999)) / math.log(1.001 / 0.999)
check("Born lifetime slopes agree with table within 5%", abs(-dq / DTAU_Q - 1) < 0.05 and abs(-dm / DTAU_ME - 1) < 0.05,
      f"dln tau/dlnQ={-dq:.3f} (table {DTAU_Q:.3f}), dln tau/dlnme={-dm:.3f} (table {DTAU_ME})")

print("\n(a) semi-analytic, Y_p")
B_a = semi_B(z)
A_a = {Qq: semi(Qq, z) for Qq in QQ}
for Qq in QQ:
    print(f"     Q_q={Qq}: A={A_a[Qq]:+.3f}  B={B_a:+.3f}")
gf_t = semi(2.05, z, flags=("GF",))
me_t = semi(2.05, z, flags=("me",))
q_t = semi(2.05, z, flags=("Q",))
print(f"     terms at Q_q=2.05: G_F {gf_t:+.3f}, m_e {me_t:+.3f}, Q {q_t:+.3f}")
check("(a) terms add up to total", abs(gf_t + me_t + q_t - A_a[2.05]) < 0.01)

print("\n(a) variants (error band), A at Q_q=2.05 and B")
var = []
for label, zz, kw in (("z x10", 10 * z, {}), ("z /10", z / 10, {}), ("T_nu = T_gamma", None, {"equal_tnu": True})):
    zz = calibrate(**kw) if zz is None else zz
    a, b = semi(2.05, zz, **kw), semi_B(zz, **kw)
    var.append((a, b))
    print(f"     {label:16s} A={a:+.3f} B={b:+.3f}  Y_p0={Yp(0, 0, 2.05, zz, **kw):.4f}")
check("(a) doubling step count changes A by < 0.01", abs(semi(2.05, z, steps=440) - A_a[2.05]) < 0.01)
check("(a) variants stay within +-25% (A) and +-50% (B)",
      all(abs(a / A_a[2.05] - 1) < 0.25 and abs(b / B_a - 1) < 0.5 for a, b in var))

print("\n(b) table, Dent-Stern-Wetterich Table 1 + Table 4")
T = {Qq: (table(Qq, 1), table(Qq, 0)) for Qq in QQ}
for Qq in QQ:
    (A, B), (Ap, Bp) = T[Qq]
    print(f"     Q_q={Qq}: A={A:+.3f} B={B:+.3f}  A'={Ap:+.3f} B'={Bp:+.3f}")
print(f"     with sigma~1/B_D (eq. 8): B'={BD_ALT[0]} B={BD_ALT[1]}")
for Qq in QQ:
    print(f"     Q_q={Qq}, m_N slope 0.17 (adds strange quark): A'={table(Qq, 0, sig=0.17)[0]:+.3f}")
q = 2.05 / Q0
terms = (4 * C["tau"][1], DTAU_ME * C["tau"][1] + C["me"][1], q * (C["QN"][1] + DTAU_Q * C["tau"][1]))
print(f"     He terms at Q_q=2.05: G_F {terms[0]:+.3f}, m_e {terms[1]:+.3f}, Q {terms[2]:+.3f}")
terms_d = (4 * C["tau"][0], DTAU_ME * C["tau"][0] + C["me"][0], q * (C["QN"][0] + DTAU_Q * C["tau"][0]),
           C["mN"][0] * SIGMA)
print(f"     D terms at Q_q=2.05: G_F {terms_d[0]:+.3f}, m_e {terms_d[1]:+.3f}, Q {terms_d[2]:+.3f}, m_N {terms_d[3]:+.3f}")
check("(b) m_e as fundamental parameter reproduces paper eq. (11) for He", abs(terms[1] - 0.40) < 0.01)
check("(b) m_e as fundamental parameter reproduces paper eq. (11) for D", abs(terms_d[1] - 0.46) < 0.01)

print("\n(c) comparison")
for Qq in QQ:
    r = A_a[Qq] / T[Qq][0][0]
    check(f"He A: same sign and within factor 2, Q_q={Qq}", 0.5 < r < 2, f"ratio (a)/(b) = {r:.2f}")
r = B_a / T[2.05][0][1]
check("He B: same sign and within factor 2", 0.5 < r < 2, f"ratio (a)/(b) = {r:.2f}")

print("\nnegative controls")
d1 = semi(2.05, z, flags=("me", "Q")) - A_a[2.05]
check("NC1 (a) G_F held fixed lowers A by the G_F term (< -1.5)", d1 < -1.5 and abs(d1 + gf_t) < 0.01, f"shift {d1:+.3f}")
d1b = table(2.05, 1, gf=0.0)[0] - T[2.05][0][0]
check("NC1 (b) G_F held fixed changes A by -4 x 0.73 = -2.92", abs(d1b + 2.92) < 1e-9, f"shift {d1b:+.3f}")
qf = semi(2.05, z, flags=("Q",), qsign=-1.0)
check("NC2 (a) flipped Q sign flips the Q term", q_t < 0 < qf and abs(qf / q_t + 1) < 0.05, f"{q_t:+.3f} -> {qf:+.3f}")
flip = table(2.05, 1, qsign=-1.0)[0]
check("NC2 (b) flipped Q sign flips the sign of A", flip > 0 > T[2.05][0][0], f"A -> {flip:+.3f}")
nob = slope(lambda d: Yp(d, 0.0, 2.05, z, flags=("BD",)))
check("NC3 K_D = 0 removes the deuteron term", abs(nob) < 1e-12)

if fails:
    print("FAIL R610: " + ", ".join(fails))
    sys.exit(1)
print("PASS R610")
