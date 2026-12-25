"""R463: STO N12 with the mass that cosmic matter gives the field. Pure Python. Units H0 = 1 in the integration.
Integration pattern from R459/check.py (ln a until m_eff/H = 12, then cosmic time)."""
from math import sqrt, exp, log, pi, asin, gamma

HB, YR = 6.582119569e-16, 3.15576e7
H0yr = 67.4 / 977.8e9
H0eV = H0yr * HB / YR
OM, OR, OB, ODM = 0.315, 9.1e-5, 0.049, 0.266
OL = 1 - OM - OR
N2, N5, fE, fN, c_p = 2.5e-12, 1.04e-16, 0.081, 0.048, 2 / 7
ZREC = 1100.0
AEQ = OR / OM
XREC = 1 / (1 + ZREC) / AEQ
C_OF = {"portal": c_p, "c0": 0.0}
MASSES = (7.4e-30, 2e-29, 5.08e-29)
CS = (0.25, 1.0, 3.0, 10.0)
CACHE = {}


def E(a):
    return sqrt(OM / a**3 + OR / a**4 + OL)


def field(mev, K=0.0):
    """phi'' + 3H phi' + (m^2 + 3 K a^-3) phi = 0, phi_ini = 1, K = C sum(q_i Omega_i)."""
    if (mev, K) in CACHE:
        return CACHE[(mev, K)]
    M2, k = (mev / H0eV)**2, 3 * K
    w2 = lambda a: M2 + k / a**3

    def rhs(N, y, p):
        a = exp(N)
        e2 = OM / a**3 + OR / a**4 + OL
        dl = -(3 * OM / a**3 + 4 * OR / a**4) / (2 * e2)
        return p, -(3 + dl) * p - w2(a) / e2 * y

    N, y, p = log(1e-7), 1.0, 0.0
    urec, zr = None, -log(1 + ZREC)
    while True:
        a = exp(N)
        r = sqrt(abs(w2(a))) / E(a)
        if urec is None and N >= zr - 1e-12:
            urec = y * y
        if r > 30 and N >= zr - 1e-12:
            break
        if N > -1e-12:
            raise ValueError("no onset")
        h = min(0.01, 0.06 / max(r, 1e-9))
        if urec is None:
            h = min(h, zr - N)
        a1 = rhs(N, y, p)
        a2 = rhs(N + h/2, y + h/2*a1[0], p + h/2*a1[1])
        a3 = rhs(N + h/2, y + h/2*a2[0], p + h/2*a2[1])
        a4 = rhs(N + h, y + h*a3[0], p + h*a3[1])
        y += h/6*(a1[0] + 2*a2[0] + 2*a3[0] + a4[0])
        p += h/6*(a1[1] + 2*a2[1] + 2*a3[1] + a4[1])
        N += h
    # adiabatic invariant from here: chi = a^{3/2} phi, A_chi^2 omega = const
    om = lambda a: sqrt(w2(a) - 2.25 * (OL - OR / (3 * a**4)))
    a = exp(N)
    A2 = (y * y + ((p + 1.5 * y) * E(a) / om(a))**2) * a**3 * om(a) / om(1.0)
    CACHE[(mev, K)] = dict(mev=mev, A2=A2, urec=urec)
    return CACHE[(mev, K)]


def K_of(key, C, dm=False):
    c = C_OF[key]
    return C * ((c + fN) * OB + (c * ODM if dm else 0.0))


def mu_of(K):
    """m_x^2/H^2 in the matter era."""
    return 3 * K / OM


def p_of(mu):
    return 0.75 * (1 - sqrt(1 - 16 * mu / 9))


def u_noMass(mu, x):
    """u(x)/u_ini with no bare mass, x = a/a_eq: exact 2F1(p, 3/2-p; 2; -x)^2 (Pfaff form, series)."""
    p = p_of(mu)
    a, b, c, z = p, 2 - (1.5 - p), 2.0, x / (1 + x)
    term, s = 1.0, 1.0
    for n in range(2000):
        term *= (a + n) * (b + n) / ((c + n) * (n + 1)) * z
        s += term
    return ((1 + x)**(-p) * s)**2


def S_analytic(mu, mev):
    """u envelope today with / without the induced mass (matter-era Bessel solution matched to 2F1)."""
    p = p_of(mu)
    nu = 0.5 - 2 * p / 3
    Kh = gamma(1.5 - 2 * p) / (gamma(1.5 - p) * gamma(2 - p))
    te = 2 * AEQ**1.5 / (3 * sqrt(OM))            # in 1/H0
    mte = mev / H0eV * te
    return (Kh * 2**nu * gamma(nu + 1) * sqrt(2 / pi))**2 * mte**(4 * p / 3)


def D_of(s, u0=0.01):
    return s["mev"] * YR / HB * u0 * s["A2"] / N5


def freefall(s, C, key, u0=0.01):
    r = sqrt(2 * abs(C) * u0 * s["A2"]) / sqrt(N2 / (2 * (C_OF[key] + fE)))
    D = D_of(s, u0)
    frac = 1.0 if r <= 1 else 2 / pi * asin(1 / r)
    dmax = D if r <= sqrt(2) else D * 2 / r * sqrt(1 - 1 / r**2)
    return frac, dmax


def row(key, C, m, dm=False):
    s, f = field(m, K_of(key, C, dm)), field(m)
    frac, dmax = freefall(s, C, key)
    return dict(a=s["urec"], b=s["A2"] / f["A2"], c=D_of(s), frac=frac, dmax=dmax)


def lower_edge(K, atrec, lm0=log(6e-30)):
    """mass where the drift envelope equals N5 (secant in ln m on ln D); 0 if D stays below N5 down to 1e-31 eV."""
    def g(lm):
        s = field(exp(lm), K)
        return log(D_of(s, 0.01 / s["urec"] if atrec else 0.01))
    if g(log(1e-31)) < 0:
        return 0.0
    x0, x1 = lm0, lm0 - 0.3
    g0, g1 = g(x0), g(x1)
    for _ in range(30):
        x0, x1, g0 = x1, x1 - g1 * (x1 - x0) / (g1 - g0), g1
        g1 = g(x1)
        if abs(g1) < 3e-4:
            return exp(x1)
    raise ValueError("no convergence")


Hrec = H0eV * E(1 / (1 + ZREC))
MHI = 1.5 * Hrec


def upper_eff(K):
    """onset redefined with the total mass at z_rec: m^2 + 3K H0^2 (1+z)^3 = (1.5 H_rec)^2."""
    return sqrt(max(MHI**2 - 3 * K * H0eV**2 * (1 + ZREC)**3, 0.0))


def u_rec(mev, K):
    """u(z_rec)/u_ini only."""
    M2 = (mev / H0eV)**2

    def rhs(N, y, p):
        a = exp(N)
        e2 = OM / a**3 + OR / a**4 + OL
        dl = -(3 * OM / a**3 + 4 * OR / a**4) / (2 * e2)
        return p, -(3 + dl) * p - (M2 + 3 * K / a**3) / e2 * y

    N, y, p, zr = log(1e-7), 1.0, 0.0, -log(1 + ZREC)
    n = int((zr - N) / 0.01) + 1
    h = (zr - N) / n
    for _ in range(n):
        a1 = rhs(N, y, p)
        a2 = rhs(N + h/2, y + h/2*a1[0], p + h/2*a1[1])
        a3 = rhs(N + h/2, y + h/2*a2[0], p + h/2*a2[1])
        a4 = rhs(N + h, y + h*a3[0], p + h*a3[1])
        y += h/6*(a1[0] + 2*a2[0] + 2*a3[0] + a4[0])
        p += h/6*(a1[1] + 2*a2[1] + 2*a3[1] + a4[1])
        N += h
    return y * y


def upper_same_urec(K, target):
    """bare mass at which u(z_rec)/u_ini equals the free field's value at STO's edge; 0 if never."""
    lo, hi = 1e-31, MHI
    if u_rec(lo, K) < target:
        return 0.0
    for _ in range(14):
        mid = sqrt(lo * hi)
        lo, hi = (mid, hi) if u_rec(mid, K) > target else (lo, mid)
    return sqrt(lo * hi)


def screening(rho_gcc, qC, R_m):
    M = 2.435e27
    rho = rho_gcc * 4.310e18
    mx = sqrt(qC * rho) / M
    return mx, 1.97327e-7 / mx, mx * R_m / 1.97327e-7


def near(x, y, tol=0.015):
    return abs(x - y) <= tol * max(abs(y), 0.0) + 0.0015


if __name__ == "__main__":
    print(f"H_rec={Hrec:.3g} eV  STO upper edge 1.5 H_rec={MHI:.4g} eV  x_rec={XREC:.3f}")
    T = {}
    for dm in (False, True):
        for key in (("portal",) if dm else ("c0", "portal")):
            for C in CS:
                K = K_of(key, C, dm)
                for m in MASSES:
                    d = T[(dm, key, C, m)] = row(key, C, m, dm)
                    extra = ""
                    mu = mu_of(K)
                    if mu < 9 / 16:
                        extra = f" | analytic u_rec(m=0)={u_noMass(mu, XREC):.3f} S={S_analytic(mu, m) / S_analytic(0, m):.3f}"
                    print(f"{'DM' if dm else 'b '} {key:6s} C={C:<5} m={m:.3g} mu={mu:.3f} urec={d['a']:.3f} S={d['b']:.4f} "
                          f"D/N5={d['c']:.4f} frac={d['frac']:.3f} dmax/N5={d['dmax']:.4f}{extra}")

    print("-- analytic against numerics")
    worst_s = worst_u = 0
    for (dm, key, C, m), d in T.items():
        mu = mu_of(K_of(key, C, dm))
        if mu < 9 / 16:
            if mu < 0.16:
                worst_s = max(worst_s, abs(S_analytic(mu, m) / S_analytic(0, m) / d["b"] - 1))
            if m == MASSES[0]:
                worst_u = max(worst_u, abs(u_noMass(mu, XREC) / d["a"] - 1))
    print(f"worst S error {worst_s:.3f}, worst u_rec error at lowest mass {worst_u:.4f}")
    assert worst_s < 0.09 and worst_u < 0.02

    print("-- windows")
    free_urec = u_rec(MHI, 0.0)
    W = {}
    for name, K in (("free", 0.0), ("c0 C=.25", K_of("c0", .25)), ("portal C=.25", K_of("portal", .25)),
                    ("portal C=1", K_of("portal", 1.0)), ("portal C=.25 DM", K_of("portal", .25, True)),
                    ("portal C=1 DM", K_of("portal", 1.0, True))):
        lo1 = lower_edge(K, False)
        lo2 = lower_edge(K, True, log(lo1) if lo1 else log(6e-30))
        hi1, hi2 = upper_eff(K), upper_same_urec(K, free_urec)
        s = field(MHI, K)
        W[name] = (lo1, lo2, MHI, hi1, hi2, s["urec"], D_of(s), D_of(s, .01 / s["urec"]))
        print(f"{name:16s} lo(u_ini)={lo1:.3g} lo(u_rec)={lo2:.3g} hi_eff={hi1:.4g} hi_same_urec={hi2:.3g} "
              f"urec(MHI)={s['urec']:.3f} D(MHI)={W[name][6]:.3f}/{W[name][7]:.3f}")

    print("-- screening")
    for name, rho, R in (("Earth", 5.5, 6.371e6), ("Sun", 1.41, 6.96e8)):
        mx, lam, mR = screening(rho, 1.0, R)
        print(f"{name}: m_x={mx:.3g} eV sqrt(qC), length={lam:.3g} m/sqrt(qC), m_x R={mR:.3g} sqrt(qC)")

    # asserts: (urec, S, D/N5, frac, dmax/N5) at the three masses
    EXP = {
        (False, 'c0', 0.25): [(0.9851, 0.9812, 0.9999, 0.2104, 0.6138), (0.9472, 0.9855, 0.4052, 0.6326, 0.4052), (0.7331, 0.9891, 0.182, 1.0, 0.182)],
        (False, 'c0', 1.0): [(0.9594, 0.9269, 0.9445, 0.1068, 0.3109), (0.9224, 0.9431, 0.3878, 0.2818, 0.3002), (0.7134, 0.957, 0.1761, 1.0, 0.1761)],
        (False, 'c0', 3.0): [(0.8937, 0.795, 0.8101, 0.06638, 0.1677), (0.8589, 0.8381, 0.3446, 0.169, 0.1745), (0.663, 0.876, 0.1612, 0.4187, 0.156)],
        (False, 'c0', 10.0): [(0.6929, 0.4559, 0.4645, 0.04797, 0.06974), (0.6652, 0.5487, 0.2256, 0.1137, 0.07885), (0.5096, 0.6395, 0.1177, 0.2563, 0.08486)],
        (False, 'portal', 0.25): [(0.9347, 0.8761, 0.8927, 0.1032, 0.2844), (0.8985, 0.903, 0.3713, 0.27, 0.2785), (0.6944, 0.9263, 0.1705, 0.8378, 0.1705)],
        (False, 'portal', 1.0): [(0.775, 0.5829, 0.594, 0.06309, 0.117), (0.7444, 0.6612, 0.2718, 0.1546, 0.1269), (0.5722, 0.7341, 0.1351, 0.3658, 0.1233)],
        (False, 'portal', 3.0): [(0.4572, 0.18, 0.1835, 0.06555, 0.03751), (0.438, 0.2749, 0.113, 0.1381, 0.04752), (0.331, 0.3863, 0.07109, 0.2848, 0.05546)],
        (False, 'portal', 10.0): [(0.04158, 0.004173, 0.004253, 0.2411, 0.002922), (0.03911, 0.01127, 0.004634, 0.3957, 0.004388), (0.02586, 0.03616, 0.006654, 0.564, 0.006654)],
        (True, 'portal', 0.25): [(0.6976, 0.4628, 0.4715, 0.1426, 0.2042), (0.6697, 0.555, 0.2282, 0.3518, 0.2039), (0.5132, 0.6449, 0.1187, 1.0, 0.1187)],
        (True, 'portal', 1.0): [(0.2097, 0.02998, 0.03055, 0.2874, 0.02399), (0.2, 0.07715, 0.03172, 0.4971, 0.03172), (0.1465, 0.1576, 0.029, 1.0, 0.029)],
        (True, 'portal', 3.0): [(0.0001026, 0.0029, 0.002956, 0.6008, 0.002956), (0.0001402, 0.007143, 0.002937, 1.0, 0.002937), (0.0004796, 0.01295, 0.002384, 1.0, 0.002384)],
        (True, 'portal', 10.0): [(0.0009605, 0.0006947, 0.0007078, 0.7222, 0.0007078), (0.0009757, 0.001704, 0.0007005, 1.0, 0.0007005), (0.001063, 0.003868, 0.0007118, 1.0, 0.0007118)],
    }
    for k, vals in EXP.items():
        for m, v in zip(MASSES, vals):
            d = T[k + (m,)]
            for got, want in zip((d["a"], d["b"], d["c"], d["frac"], d["dmax"]), v):
                assert near(got, want), (k, m, got, want)
    WIN = {'free': (7.55e-30, 7.603e-30, 5.077e-29, 5.076e-29), 'c0 C=.25': (7.399e-30, 7.52e-30, 5.072e-29, 5.003e-29), 'portal C=.25': (6.527e-30, 7.027e-30, 5.043e-29, 4.53e-29), 'portal C=1': (3.887e-30, 5.298e-30, 4.941e-29, 2.119e-29), 'portal C=.25 DM': (2.72e-30, 4.357e-30, 4.885e-29, 0.0), 'portal C=1 DM': (0.0, 0.0, 4.258e-29, 0.0)}
    for name, vals in WIN.items():
        for got, want in zip((W[name][0], W[name][1], W[name][3], W[name][4]), vals):
            assert abs(got - want) <= 0.01 * want, (name, got, want)
    print("-- negative C, portal, baryons only")
    for C, vals in {-0.25: [(1.056, 1.14, 1.161), (1.016, 1.106, 0.4549), (0.7877, 1.079, 0.1986)], -1.0: [(1.263, 1.671, 1.703), (1.216, 1.49, 0.6127), (0.9474, 1.352, 0.2488)], -10.0: [(8.266, 79.64, 81.15), (8.001, 33.17, 13.64), (6.484, 15.33, 2.821)]}.items():
        for m, v in zip(MASSES, vals):
            d = row("portal", C, m)
            print(f"C={C} m={m:.3g} urec={d['a']:.3f} S={d['b']:.3f} D/N5={d['c']:.3f}")
            assert all(near(g, w) for g, w in zip((d["a"], d["b"], d["c"]), v)), (C, m)
    for C in (-0.25, -1.0):
        print(f"C={C} lower edge {lower_edge(K_of('portal', C), False, log(1e-29)):.3g} eV")
    print("PASS R463")
