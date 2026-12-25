"""R454: free quadratic field in flat LCDM + radiation; phase today against free fall (N2) and clocks (N5).
Pure Python. Masses in eV, times in years, phi in units of the frozen value phi_ini."""
from math import sqrt, exp, log, cos, sin, asin, atan2, pi

HBAR, YR = 6.582119569e-16, 3.15576e7
EVY = HBAR / YR                               # eV per (1/yr)
H0, OM, OR = 67.4 / 977.8e9, 0.315, 9.1e-5    # STO core_numbers
N2, N5, FE, U0, ZREC = 2.5e-12, 1.04e-16, 0.081, 0.01, 1100.0
CS = {"portal": 2 / 7, "c0": 0.0}
BMAX = {k: sqrt(N2 / (2 * (c + FE))) for k, c in CS.items()}
TABLE = [7.4e-30, 1e-29, 2e-29, 3e-29, 5.08e-29]


def e2(a, om=OM):
    return om / a**3 + OR / a**4 + (1 - om - OR)


def onset(mh, om, w0=0.02):
    lo, hi = -30.0, 0.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mh / sqrt(e2(exp(mid), om)) < w0 else (lo, mid)
    return lo


def rk4(mh, om, n, y, p, nend, hmax):
    """phi_NN + (3 + dlnH/dN) phi_N + (m/H)^2 phi = 0, N = ln a. Returns phi, dphi/dN at nend."""
    ol, m2 = 1 - om - OR, mh * mh

    def coef(x):
        a = exp(x)
        m_, r_ = om / a**3, OR / a**4
        E = m_ + r_ + ol
        return 3 - (3 * m_ + 4 * r_) / (2 * E), m2 / E

    c0 = coef(n)
    while n < nend - 1e-13:
        h = min(0.01, hmax / max(sqrt(c0[1]), 1e-9), nend - n)
        cm, c1 = coef(n + h / 2), coef(n + h)
        k1y, k1p = p, -c0[0] * p - c0[1] * y
        y2, p2 = y + h / 2 * k1y, p + h / 2 * k1p
        k2p = -cm[0] * p2 - cm[1] * y2
        y3, p3 = y + h / 2 * p2, p + h / 2 * k2p
        k3p = -cm[0] * p3 - cm[1] * y3
        y4, p4 = y + h * p3, p + h * k3p
        k4p = -c1[0] * p4 - c1[1] * y4
        y += h / 6 * (p + 2 * p2 + 2 * p3 + p4)
        p += h / 6 * (k1p + 2 * k2p + 2 * k3p + k4p)
        n += h
        c0 = c1
    return y, p


def solve(mev, h0=H0, om=OM, full=False, hmax=0.08):
    """Today's phi, phi_dot/m, envelope A, phase theta (phi = A cos theta), phi at z_rec; all per phi_ini."""
    mh = mev / EVY / h0
    n = onset(mh, om)
    y, p = 1.0, -(mh * mh / e2(exp(n), om)) / 5       # frozen, radiation-era slope
    nrec = -log(1 + ZREC)
    yrec, prec = rk4(mh, om, n, y, p, nrec, hmax)
    nm = 0.0 if full else max(nrec, onset(mh, om, 150.0))
    y, p = rk4(mh, om, nrec, yrec, prec, nm, hmax)
    # chi = a^1.5 phi obeys chi_tt + omega^2 chi = 0, omega^2 = m^2 - (9/4) H^2 (Omega_L - Omega_r/3)
    a = exp(nm)
    ol = 1 - om - OR

    def omega_over_m(x):
        return sqrt(1 - 2.25 * (ol - OR / exp(4 * x) / 3) / mh**2)

    chi = a**1.5 * y
    chit = a**1.5 * (p + 1.5 * y) * sqrt(e2(a, om)) / mh      # chi_t / m
    w = omega_over_m(nm)
    B = sqrt(chi**2 + (chit / w) ** 2)
    th = atan2(-chit / w, chi)
    if nm < 0:                                                # Simpson for int omega dt
        K = 4000
        d = -nm / K
        s = 0.0
        for i in range(K + 1):
            x = nm + i * d
            s += (1 if i in (0, K) else 4 if i % 2 else 2) * omega_over_m(x) * mh / sqrt(e2(exp(x), om))
        th += s * d / 3
    w1 = omega_over_m(0.0)
    A = B * sqrt(w / w1)                                      # WKB amplitude
    phi = A * cos(th)
    v = -A * w1 * sin(th) - 1.5 * phi / mh                    # phi_dot / m
    return dict(mev=mev, mh=mh, phi=phi, v=v, A=A, th=th % (2 * pi), thtot=th, yrec=yrec)


def derived(s, C=0.25, key="portal", u0=U0):
    m = s["mev"] / EVY
    upk = u0 * s["A"] ** 2                        # peak u today
    r = sqrt(2 * C * upk) / BMAX[key]
    D = m * upk                                   # drift amplitude /yr
    frac = 1.0 if r <= 1 else 2 / pi * asin(1 / r)
    dmax = D if r <= sqrt(2) else D * 2 / r * sqrt(1 - 1 / r**2)
    ophi = (m * s["A"] / H0) ** 2 * (2 * u0 / C) / 6
    return dict(upk=upk, ubar=upk / 2, r=r, D=D / N5, frac=frac, dmax=dmax / N5, ophi=ophi,
                drift_now=2 * C * (u0 / C) * s["phi"] * s["v"] * m / N5)


def age(h0=H0, om=OM):
    ol = 1 - om - OR
    K, L = 4000, 0.0
    f = lambda x: x / sqrt(om * x + OR + ol * x**4)          # dt H0 = a da / sqrt(..)
    d = 1.0 / K
    for i in range(K + 1):
        L += (1 if i in (0, K) else 4 if i % 2 else 2) * f(i * d)
    return L * d / 3 / h0


def wrap(x):
    return (x + pi) % (2 * pi) - pi


def combined(s, C, key, nth=200001):
    """Fraction of phases passing free fall AND clocks (envelope level, brute force on [0, pi/2])."""
    d = derived(s, C, key)
    ff = cl = 0
    for i in range(nth):
        t = (i + 0.5) * pi / 2 / nth
        a = cos(t) * d["r"] <= 1
        ff += a
        cl += a and d["D"] * abs(sin(2 * t)) <= 1
    return ff / nth, cl / nth


if __name__ == "__main__":
    t0 = age()
    print(f"beta_max portal {BMAX['portal']:.4g}  c0 {BMAX['c0']:.4g}")
    print(f"t0 = {t0/1e9:.3f} Gyr, pi/t0 = {pi*HBAR/(t0*YR):.3g} eV, m t0 = {TABLE[0]/EVY*t0:.0f} .. {TABLE[-1]/EVY*t0:.0f}")
    assert 13.7e9 < t0 < 13.9e9 and abs(pi * HBAR / (t0 * YR) / 4.75e-33 - 1) < 0.01

    print("-- table (full RK4 to today)")
    sols = {}
    for mev in TABLE:
        s = sols[mev] = solve(mev, full=True)
        w = solve(mev)                                        # WKB from m/H = 150
        dth = wrap(s["th"] - w["th"])
        assert abs(dth) < 0.05 and abs(w["A"] / s["A"] - 1) < 2e-3
        xi = s["mh"] / sqrt(e2(s["A"] ** (2 / 3)))           # audited definition: (A/phi_ini)^2 = (1+z_osc)^-3, H(z_osc) = m/xi
        assert 1.50 < xi < 1.55
        d = derived(s)
        print(f"m={mev:.3g} m/H0={s['mh']:.0f} xi={xi:.4f} theta0={s['th']:.3f} (WKB diff {dth:+.4f}) "
              f"phi_rec^2={s['yrec']**2:.3f} upk={d['upk']:.3g} D/N5={d['D']:.3f} Ophi={d['ophi']:.4f} drift now/N5={d['drift_now']:+.3f}")
    print("-- per coupling")
    rows = {}
    for key in CS:
        for C in (0.25, 1.0, 10.0):
            for mev in TABLE:
                d = rows[key, C, mev] = derived(sols[mev], C, key)
                print(f"{key} C={C} m={mev:.3g} r={d['r']:.3f} frac={d['frac']:.3f} dmax/N5={d['dmax']:.3f} D/N5={d['D']:.3f} Ophi={d['ophi']:.5f} ubar={d['ubar']:.3g}")
    print("-- normalisation u(z_rec) = 1 % instead of frozen value (C=0.25)")
    for mev in TABLE:
        s = sols[mev]
        for key in CS:
            d = derived(s, 0.25, key, U0 / s["yrec"] ** 2)
            print(f"{key} m={mev:.3g} r={d['r']:.3f} frac={d['frac']:.3f} dmax/N5={d['dmax']:.3f} D/N5={d['D']:.3f} Ophi={d['ophi']:.4f}")

    print("-- phase sensitivity")
    for mev in (TABLE[0], TABLE[-1]):
        base = solve(mev)["thtot"]
        dm = (solve(mev * (1 + 1e-5))["thtot"] - base) / (mev * 1e-5 / EVY)
        dh = (solve(mev, h0=H0 * 1.001)["thtot"] - base) / 0.001
        do = (solve(mev, om=OM * 1.001)["thtot"] - base) / 0.001
        print(f"m={mev:.3g}: dtheta/dm / t0 = {dm/t0:.4f}; dtheta/dlnH0 = {dh:.0f}; dtheta/dlnOm = {do:.0f} rad")
        assert abs(dm / t0 - 1) < 0.01 and abs(dh) > 0.9 * mev / EVY * t0

    print("-- phase average over a narrow mass range (2000 masses over 4 cycles)")
    for mev in (7.4e-30, 3e-29):
        dm = 4 * pi * HBAR / (t0 * YR) / 2000
        ref = solve(mev)
        for key in CS:
            n = 0
            for i in range(2000):
                th = ref["thtot"] + i * dm / EVY * t0          # linear phase, checked above
                n += abs(cos(th)) * derived(ref, 0.25, key)["r"] <= 1
            f = derived(ref, 0.25, key)["frac"]
            assert abs(n / 2000 - f) < 0.01
        # direct solves at spot masses confirm the linear phase
        for i in (137, 911, 1999):
            s = solve(mev + i * dm)
            assert abs(wrap(s["thtot"] - ref["thtot"] - i * dm / EVY * t0)) < 0.08
    print("ok")

    print("-- whole window: 121 masses, log spaced (C=0.25)")
    lo, hi = TABLE[0], TABLE[-1]
    grid = [solve(lo * (hi / lo) ** (i / 120)) for i in range(121)]
    for i in range(0, 121, 10):
        g = grid[i]
        print(f"  m={g['mev']:.3g} theta0={g['th']:.3f} A/phi_ini={g['A']:.4g}")
    for key, wl, wm in (("portal", 0.298, 0.390), ("c0", 0.648, 0.802)):
        ds = [derived(g, 0.25, key) for g in grid]
        t = [0.5 if i in (0, 120) else 1.0 for i in range(121)]
        flog = sum(w * d["frac"] for w, d in zip(t, ds)) / 120
        flin = sum(w * d["frac"] * g["mev"] for w, d, g in zip(t, ds, grid)) / sum(w * g["mev"] for w, g in zip(t, grid))
        assert abs(flog - wl) < 0.003 and abs(flin - wm) < 0.003
        dm = max(d["dmax"] for d in ds)
        full = next((g["mev"] for g, d in zip(grid, ds) if d["r"] <= 1), None)
        print(f"  {key}: passing fraction, uniform in log m {flog:.3f}, uniform in m {flin:.3f}; max drift after free fall /N5 {dm:.3f}; all phases pass from m={full}")

    print("-- low masses")
    for mev in (7.4e-30, 3e-30, 1e-30):
        s = solve(mev, full=True)
        # envelope at z = 4.2, matter-era scaling a^-3
        upk = U0 * s["A"] ** 2
        uq = upk * 5.2**3
        for key in CS:
            d = derived(s, 0.25, key)
            ff, both = combined(s, 0.25, key)
            assert abs(ff - d["frac"]) < 1e-4 and abs(both - ff) < 1e-4
            print(f"{key} m={mev:.2g} r={d['r']:.2f} frac={d['frac']:.4f} both={both:.4f} D/N5={d['D']:.2f} dmax/N5={d['dmax']:.3f} u_env(z=4.2)={uq:.3g} phi_rec^2={s['yrec']**2:.4f}")
    # quasar bound 5.3e-6 met by the envelope down to
    s = solve(1e-30, full=True)
    mq = 1e-30 * sqrt(U0 * s["A"] ** 2 * 5.2**3 / 5.3e-6)
    print(f"quasar envelope saturates near m = {mq:.2g} eV")

    # asserted table values (C = 0.25): r, phase fraction, drift ceiling /N5, drift amplitude /N5
    EXPECT = {("portal", 7.4e-30): (6.62, 0.097, 0.304, 1.019), ("portal", 1e-29): (4.95, 0.129, 0.305, 0.770),
              ("portal", 2e-29): (2.56, 0.256, 0.296, 0.411), ("portal", 3e-29): (1.75, 0.388, 0.270, 0.288),
              ("portal", 5.08e-29): (1.07, 0.764, 0.184, 0.184), ("c0", 7.4e-30): (3.11, 0.208, 0.620, 1.019),
              ("c0", 1e-29): (2.33, 0.283, 0.598, 0.770), ("c0", 2e-29): (1.20, 0.626, 0.411, 0.411),
              ("c0", 3e-29): (0.82, 1.0, 0.288, 0.288), ("c0", 5.08e-29): (0.50, 1.0, 0.184, 0.184)}
    for (key, mev), v in EXPECT.items():
        d = rows[key, 0.25, mev]
        for got, val in zip((d["r"], d["frac"], d["dmax"], d["D"]), v):
            assert abs(got - val) < 0.006 + 0.002 * val, (key, mev, got, val)
    for C in (1.0, 10.0):                                     # r ~ sqrt(C), D independent of C
        for mev in TABLE:
            a, b = rows["portal", 0.25, mev], rows["portal", C, mev]
            assert abs(b["r"] / a["r"] - sqrt(C / 0.25)) < 1e-9 and abs(b["D"] / a["D"] - 1) < 1e-9
    print("PASS R454")
