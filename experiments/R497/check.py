"""R497: own recomputation of the numbers in the STO branch at c2203aa1 (N12 third note, what-would-refute).
Pure Python, imports nothing from any repository. Run: python3 -B experiments/R497/check.py (a few seconds).
Typed inputs: H0 = 67.4 km/s/Mpc, Om = 0.315, Or = 9.1e-5, Ob = 0.0493, f = 45/938.9, Q_Earth = 0.081,
du/dPhi bound D (both 2.5e-12, as printed, and 2.468e-12), drift bound 1.038e-16 per year."""
from math import asin, cos, exp, log, pi, sin, sqrt

HBAR, YEAR = 6.582119569e-16, 3.15576e7
H0Y = 67.4 / 3.0856775814e19 * YEAR          # per year
H0 = H0Y * HBAR / YEAR                        # eV
OM, OR, OB = 0.315, 9.1e-5, 0.0493
OL = 1 - OM - OR
F, P, QE, DRIFT = 45 / 938.9, 2 / 7, 0.081, 1.038e-16
MASS = (7.40e-30, 2e-29, 5.077e-29)


def rk4(f, t, y, p, h):
    a = f(t, y, p)
    b = f(t + h / 2, y + h / 2 * a[0], p + h / 2 * a[1])
    c = f(t + h / 2, y + h / 2 * b[0], p + h / 2 * b[1])
    d = f(t + h, y + h * c[0], p + h * c[1])
    return (y + h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0]), p + h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1]))


def envelope_u(m, c, C):
    """Today's envelope of u per frozen u: RK4 in ln a until m_eff/H > 25, then adiabatic invariant."""
    M2, k = (m / H0)**2, 3 * C * (c + F) * OB
    e2 = lambda a: OM / a**3 + OR / a**4 + OL

    def f(N, y, p):
        a = exp(N)
        E = e2(a)
        return p, -(3 - (3 * OM / a**3 + 4 * OR / a**4) / (2 * E)) * p - (M2 + k / a**3) / E * y
    N, y, p = log(1e-6), 1.0, 0.0
    while True:
        a = exp(N)
        r = sqrt((M2 + k / a**3) / e2(a))
        if r > 25:
            break
        h = min(0.02, 0.12 / max(r, 1e-9))
        y, p = rk4(f, N, y, p, h)
        N += h
    om = lambda a: sqrt(M2 + k / a**3 - 2.25 * (OL - OR / (3 * a**4)))
    return (y * y + ((p + 1.5 * y) * sqrt(e2(a)) / om(a))**2) * a**3 * om(a) / om(1.0)


def top_u(m, c, C, u=0.01):
    return envelope_u(m, c, C) * u


def least_C(m, c, x):
    lo, hi = 0.05, 8.0
    for _ in range(14):
        C = sqrt(lo * hi)
        lo, hi = (C, hi) if (m / H0)**2 * top_u(m, c, C) / (3 * C * OM) > x else (lo, C)
    return sqrt(lo * hi)


def y_max(c, C, top, D):
    return D / (2 * (c + QE)) / (2 * C * top)


def passing(m, c, C, top, D, n=2000):
    y = y_max(c, C, top, D)
    half = pi / 2 if y >= 1 else asin(sqrt(y))
    w = m / HBAR * YEAR
    ok = sum(abs(2 * top * cos(t) * (w * sin(t) + 1.5 * H0Y * cos(t))) <= DRIFT
             for t in (pi / 2 - half + 2 * half * (i + .5) / n for i in range(n)))
    return ok / n * 2 * half / pi


def plasma_min(C):
    """Smallest u(T)/u(after annihilation) for 1 >= T >= 0.07 MeV, c = 0. Own e+- gas, T_nu decoupled."""
    me = 0.511

    def fermi(x):
        h, r, t = 0.1, 0.0, 0.0
        for j in range(1, 350):
            y = j * h
            E = sqrt(y * y + x * x)
            w = y * y / (exp(min(E, 500)) + 1) * h / (2 * pi * pi)
            r += w * E
            t += w * x * x / E
        return r, t
    g = pi * pi / 15
    nu1 = 6 * fermi(0)[0]
    rows, N, prev = [], 0.0, None
    for i in range(601):
        T = 2.0 * (0.005 / 2.0)**(i / 600)           # neutrinos decoupled at 2 MeV, a from photons + e+-
        r, t = fermi(me / T)
        s = 4 * g / 3 + 4 * (4 * r - t) / 3
        if prev:
            N -= log(s * T**3 / (prev[1] * prev[0]**3)) / 3
        else:
            N0, T0 = 0.0, T
        rows.append((N, T, 4 * t / (g + 4 * r + nu1 * (exp(-N) * T0 / T)**4)))
        prev = (T, s)
    y, p, vals = 1.0, 0.0, []
    for (N0_, T0_, S0), (N1, T1, S1) in zip(rows, rows[1:]):
        def f(N, y, p):
            S = S0 + (S1 - S0) * (N - N0_) / (N1 - N0_)
            return p, -(1 + S / 2) * p - 3 * C * S * y
        y, p = rk4(f, N0_, y, p, N1 - N0_)
        if 0.07 <= T1 <= 1.0:
            vals.append(y * y)
    return min(vals) / (y + p)**2


def main():
    out = {}
    for c in (0.0, P):
        Cs = [least_C(m, c, 0.0085) for m in MASS]
        tops = [top_u(m, c, C) for m, C in zip(MASS, Cs)]
        ps = [passing(m, c, C, t, 2.468e-12) for m, C, t in zip(MASS, Cs, tops)]
        ff = max(y_max(c, C, t, 2.468e-12) for C, t in zip(Cs, tops)) / sin(0.025 * pi)**2
        clk = max(DRIFT / (t * m / HBAR * YEAR) for m, t in zip(MASS, tops)) / sin(0.025 * pi)
        # clk: clocks with no other test (turnaround phases count too); clk / 2: clocks improved, free fall kept
        print("c=%.3f clock improvement to leave under 5%%: %.0f with free fall kept, %.0f with no other test"
              % (c, clk / 2, clk))
        assert 35 < clk / 2 < 48
        loose = least_C(MASS[0], c, 0.0171)
        out[c] = (Cs, ps, ff, loose)
        print("c=%.3f C=%s pass=%s freefall_factor=%.0f loose_C=%.2f" %
              (c, [round(x, 2) for x in Cs], [round(100 * x, 1) for x in ps], ff, loose))
        print("  pass with D=2.5e-12:", [round(100 * passing(m, c, C, t, 2.5e-12), 1) for m, C, t in zip(MASS, Cs, tops)])
        assert loose > 0.25
    assert [round(x, 1) for x in (min(out[0.0][0]), max(out[0.0][0]))] == [0.9, 1.2]
    assert [round(x, 1) for x in (min(out[P][0]), max(out[P][0]))] == [0.7, 0.9]
    assert abs(100 * out[0.0][1][0] - 11) < 1 and abs(100 * out[0.0][1][2] - 77) < 1
    assert abs(100 * out[P][1][0] - 7) < 1 and abs(100 * out[P][1][2] - 38) < 1
    assert 135 < out[0.0][2] < 160 and 45 < out[P][2] < 55
    mins = [0.01 * plasma_min(C) for C in out[0.0][0]]
    print("least shift 1 to 0.07 MeV, c=0:", [round(100 * x, 2) for x in mins])
    assert all(1.5 < 100 * x < 2.0 for x in mins)
    high = 0.01 * plasma_min(3 * out[0.0][0][2])
    print("upper mass at 3 C_min: %.2f %%" % (100 * high))
    assert high < 0.0086                      # pointwise, a larger C does not make nucleosynthesis worse
    # free fall: excess over the limit scales as (shift per unit excursion / 3.3e-5)^2
    for d in (0.02, 0.01):
        print("excess at %.0f %% per M_Pl: %.1e (strongest single limit)" % (100 * d, (d / 3.3e-5)**2))
    assert (0.01 / 3.3e-5)**2 < 1e5
    print("PASS R497")


main()
