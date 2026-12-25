"""R466: independent integration for R463. Pure Python. Full RK4 to a = 1 (no adiabatic shortcut). H0 = 1.
phi'' + 3H phi' + (m^2 + 3 C S(a)) phi = 0, S(a) = sum q_X rho_X(trace)/rho_crit,0."""
from math import sqrt, exp, log, pi

HB, YR = 6.582119569e-16, 3.15576e7
H0yr = 67.4 / 977.8e9
H0eV = H0yr * HB / YR
OM, OR, OB, ODM = 0.315, 9.1e-5, 0.049, 0.266
OL = 1 - OM - OR
N5, fN, cP = 1.04e-16, 0.048, 2 / 7
ML, MU = 7.4e-30, 5.08e-29
ZR = 1100.0
KB = 8.617333e-5                       # eV/K
TNU0 = 2.7255 * KB * (4 / 11)**(1 / 3)
RHOC = 8.0992e-11 * 0.674**2           # rho_crit = 8.099e-11 h^2 eV^4


def nu_trace_table():
    """rho - 3p of one massive Dirac-counted (g = 2) neutrino family, F(m/T) = int x^2 y^2/(E (e^x+1))."""
    out = []
    for i in range(241):
        y = exp(log(1e-3) + i * (log(1e5) - log(1e-3)) / 240)
        h, s = 0.1, 0.0
        for j in range(1, 400):
            x = j * h
            s += x * x / (sqrt(x * x + y * y) * (exp(x) + 1))
        out.append((log(y), y * y * s * h))
    return out


TAB = nu_trace_table()
L0, DL = TAB[0][0], TAB[1][0] - TAB[0][0]


def nu_source(a, m):
    """(rho - 3p)/rho_crit,0 for one family of mass m (g = 2: nu + antinu)."""
    T = TNU0 / a
    ly = log(m / T)
    if ly < L0:
        F = TAB[0][1] * exp(2 * (ly - L0))
    elif ly >= TAB[-1][0]:
        F = TAB[-1][1] * exp(ly - TAB[-1][0])
    else:
        t = (ly - L0) / DL
        i = min(int(t), 239)
        F = TAB[i][1] + (t - i) * (TAB[i + 1][1] - TAB[i][1])
    return 2 / (2 * pi * pi) * T**4 * F / RHOC


def run(mev, K, nu=None):
    """K = C sum q Omega (nonrelativistic). nu = (C q_nu, [masses]). returns (u(1100)/u_ini, u envelope today)."""
    M2 = (mev / H0eV)**2

    def w2(a):
        v = M2 + 3 * K / (a * a * a)
        if nu:
            v += 3 * nu[0] * sum(nu_source(a, m) for m in nu[1])
        return v

    def rhsN(N, y, p):
        a = exp(N)
        r, m = OR / a**4, OM / a**3
        e2 = m + r + OL
        return p, -(3 - (3 * m + 4 * r) / (2 * e2)) * p - w2(a) / e2 * y

    N, y, p = log(1e-7), 1.0, 0.0
    Nr = -log(1 + ZR)
    n = 900
    h = (Nr - N) / n
    for _ in range(n):
        k1 = rhsN(N, y, p)
        k2 = rhsN(N + h/2, y + h/2*k1[0], p + h/2*k1[1])
        k3 = rhsN(N + h/2, y + h/2*k2[0], p + h/2*k2[1])
        k4 = rhsN(N + h, y + h*k3[0], p + h*k3[1])
        y += h/6*(k1[0] + 2*k2[0] + 2*k3[0] + k4[0])
        p += h/6*(k1[1] + 2*k2[1] + 2*k3[1] + k4[1])
        N += h
    urec = y * y
    # cosmic time: (a, phi, v)
    a = exp(N)
    v = p * sqrt(OM / a**3 + OR / a**4 + OL)

    def f(a, y, v):
        H = sqrt(OM / (a*a*a) + OR / (a*a*a*a) + OL)
        return a * H, v, -3 * H * v - w2(a) * y

    while a < 1.0:
        H = sqrt(OM / a**3 + OR / a**4 + OL)
        h = min(0.1 / sqrt(abs(w2(a)) + 1e-9), 0.01 / H)
        if a * (1 + H * h) > 1.0:
            h = (1.0 - a) / (a * H)
            if h < 1e-12:
                break
        d1, y1, v1 = f(a, y, v)
        d2, y2, v2 = f(a + h/2*d1, y + h/2*y1, v + h/2*v1)
        d3, y3, v3 = f(a + h/2*d2, y + h/2*y2, v + h/2*v2)
        d4, y4, v4 = f(a + h*d3, y + h*y3, v + h*v3)
        a += h/6*(d1 + 2*d2 + 2*d3 + d4)
        y += h/6*(y1 + 2*y2 + 2*y3 + y4)
        v += h/6*(v1 + 2*v2 + 2*v3 + v4)
    H = sqrt(OM / a**3 + OR / a**4 + OL)
    chi, dchi = a**1.5 * y, a**1.5 * (v + 1.5 * H * y)
    om2 = w2(a) + 0.75 * OR / a**4 - 2.25 * OL
    return urec, (chi * chi + dchi * dchi / om2) / a**3


def D(mev, env, u0=0.01):
    return mev * YR / HB * u0 * env / N5


def K(c, C, dm=False):
    return C * ((c + fN) * OB + (c * ODM if dm else 0.0))


def annihilation_integral():
    """I = int (rho - 3p)_e / rho_tot dln a through e+- annihilation (entropy conserved, three massless nu)."""
    me = 510999.0

    def therm(T):
        y = me / T
        h = 0.05
        rho = P = tr = 0.0
        for j in range(1, 800):
            x = j * h
            E = sqrt(x * x + y * y)
            f = 1 / (exp(min(E, 600)) + 1)
            rho += x * x * E * f
            P += x**4 / (3 * E) * f
        k = 4 / (2 * pi * pi) * h * T**4
        return rho * k, P * k

    pts = []
    N = 800
    s_hi = None
    for i in range(N + 1):
        T = 2e7 * (2e3 / 2e7)**(i / N)
        re, pe = therm(T)
        rg, pg = pi**2 / 15 * T**4, pi**2 / 45 * T**4
        s = (re + pe + rg + pg) / T
        if s_hi is None:
            s_hi = s / T**3
        a = (s_hi * (2e7)**3 / s)**(1 / 3) / 2e7
        Tn = 1.0 / a                       # neutrino temperature, equal to T before annihilation
        rnu = 3 * 7 / 8 * pi**2 / 15 * Tn**4
        pts.append((log(a), (re - 3 * pe) / (re + rg + rnu)))
    return sum((pts[i + 1][0] - pts[i][0]) * (pts[i + 1][1] + pts[i][1]) / 2 for i in range(N))


def near(x, y, tol=0.015):
    return abs(x - y) <= tol * abs(y) + 0.0015


if __name__ == "__main__":
    mm = 5.5 * 4.310e18                   # eV^4; 1 g/cm^3 = 4.31e-18 GeV^4
    mx = sqrt(mm) / 2.435e27
    mxR = mx * 6.371e6 / 1.97327e-7
    print(f"Earth: rho={mm:.3g} eV^4 m_x={mx:.3g} eV m_xR={mxR:.3g} (sqrt qC)")
    assert near(mx, 2.0e-18) and near(mxR, 6.5e-5)

    free = {m: run(m, 0.0) for m in (ML, MU)}
    for m, (ur, e) in free.items():
        print(f"free m={m:.3g}: urec={ur:.3f} D/N5={D(m, e):.3f}")
    cases = [  # name, K, expected (a, b, c) lower / upper
        ("c0 C=.25", K(0, .25), ((.985, .981, 1.00), (.733, .989, .182))),
        ("portal C=.25", K(cP, .25), ((.935, .876, .893), (.694, .926, .170))),
        ("portal C=1", K(cP, 1), ((.775, .583, .594), (.572, .734, .135))),
        ("portal C=10", K(cP, 10), ((.042, .0042, .0043), (.026, .036, .0067))),
        ("DM C=.25", K(cP, .25, True), ((.698, .463, .472), (.513, .645, .119))),
        ("portal C=-.25", K(cP, -.25), ((1.056, 1.14, 1.161), (.788, 1.079, .199))),
    ]
    for name, k, exp_ in cases:
        out = []
        for m, want in zip((ML, MU), exp_):
            ur, e = run(m, k)
            got = (ur, e / free[m][1], D(m, e))
            out.append("a=%.4f b=%.4f c=%.4f" % got)
            assert all(near(g, w, 0.02) for g, w in zip(got, want)), (name, m, got, want)
        print(f"{name:14s} mu={3*k/OM:+.3f} | " + " | ".join(out))

    print("-- neutrinos coupled through v (not in R463). Masses 0.05, 0.009, 0 eV")
    for c in (0.0, cP):
        for label, q in (("Dirac", 1 + c), ("seesaw", 2 * (1 + c))):
            for C in (0.25, 3.0) if c == 0 else (0.25,):
                out = []
                for m in (ML, MU):
                    ur, e = run(m, K(c, C), (C * q, (0.05, 0.009)))
                    out.append("a=%.4f b=%.4f" % (ur, e / free[m][1]))
                print(f"c={c:.3f} C={C} {label:6s} q_nu={q:.2f} | " + " | ".join(out))
    today = sum(nu_source(1.0, m) for m in (0.05, 0.009))
    print(f"Omega_nu={today:.5f}; q Omega: baryons c=0 {fN*OB:.5f}, nu Dirac {today:.5f}, seesaw {2*today:.5f}")

    I = annihilation_integral()
    print(f"-- e+- annihilation: int Sigma dlna = {I:.3f}; du/u = -6 q_e C I = {-6*0.25*I:.3f} (C=.25, q_e=1), "
          f"{-6*0.25*(1+cP)*I:.3f} (portal)")

    print("-- N4: d_g = -0.093 d_q  <=>  c = d_g/(d_h-d_g) = -0.093")
    dq = sqrt(2) * 0.02
    gmax = 8.7e-11
    print(f"|c+0.093| < {gmax/dq:.3g}; relative {gmax/dq/0.093:.2g}")
    df = 2.833e-3                                   # Delta f(Ti, Pt), R448 review
    eta_sun = 2 * (0.093 - 0.053) * 0.02**2 * df    # Sun as source at c = -0.093 (f_Sun = 0.053, R448)
    lo, hi = sqrt(eta_sun / 6e-13), sqrt(eta_sun / 0.5e-13)   # solar-source limits assumed in R448, not opened
    print(f"Sun-sourced eta at beta = 0.02: {eta_sun:.2g}; over the ceiling in beta by {lo:.0f} to {hi:.0f}")

    print("-- edges (lower: D = N5 at u_ini = 1 %; upper B: u(1100) equals the free value at STO's edge)")
    for name, k, m in (("c0 C=.25", K(0, .25), 7.399e-30), ("portal C=.25", K(cP, .25), 6.527e-30),
                       ("portal C=1", K(cP, 1), 3.887e-30)):
        d = D(m, run(m, k)[1])
        print(f"{name}: D/N5 at {m:.4g} = {d:.3f}")
        assert abs(d - 1) < 0.01
    target = run(5.076e-29, 0.0)[0]
    for name, k, m in (("portal C=.25", K(cP, .25), 4.53e-29), ("portal C=1", K(cP, 1), 2.119e-29)):
        u = run(m, k)[0]
        print(f"{name}: urec at {m:.4g} = {u:.3f} (free at STO edge {target:.3f})")
        assert abs(u - target) < 0.005
    print("PASS R466")
