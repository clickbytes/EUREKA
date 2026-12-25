"""R496: independent review calculation of R492 (row N12). Pure Python, no imports from the repository.

Units hbar = c = 1, M reduced Planck mass, u = ln(v/Lambda_QCD) = C phi^2/(2 M^2), V = m^2 phi^2/2.
Matter action -sum m_X(u) dtau gives phi'' + 3H phi' + m^2 phi = -d rho/d phi = -C q rho phi/M^2,
so m_x^2 = 3 C H0^2 sum q_X Omega_X / a^3 (positive for C > 0), q_b = c + f.
Ends PASS R496. The asserts pin this program's own numbers to those printed in R492.
"""
from math import sqrt, exp, log, sin, cos, asin, pi

HBAR, YEAR = 6.582119569e-16, 3.15576e7
H0Y = 67.4 / 977.8e9
H0EV = H0Y * HBAR / YEAR
OM, OR, OB = 0.315, 9.1e-5, 0.049
OL = 1 - OM - OR
F, QE = 0.048, 0.081
ETA_DUDPHI, CLOCK = 2.5e-12, 1.04e-16
MASSES = (7.4e-30, 2e-29, 5.08e-29)
CS = (("c=0", 0.0), ("c=2/7", 2 / 7))


def rk4(f, t, y, p, h):
    a = f(t, y, p)
    b = f(t + h / 2, y + h / 2 * a[0], p + h / 2 * a[1])
    c = f(t + h / 2, y + h / 2 * b[0], p + h / 2 * b[1])
    d = f(t + h, y + h * c[0], p + h * c[1])
    return (y + h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0]), p + h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1]))


CACHE = {}


def history(m, K):
    """K = C sum q Omega. Returns (u(z=1100)/u_frozen, amplitude^2 of phi/phi_frozen today)."""
    if (m, K) in CACHE:
        return CACHE[m, K]
    mm = (m / H0EV)**2

    def e2(a):
        return OM / a**3 + OR / a**4 + OL

    def f(N, y, p):
        a = exp(N)
        E = e2(a)
        dl = -(3 * OM / a**3 + 4 * OR / a**4) / (2 * E)
        return p, -(3 + dl) * p - (mm + 3 * K / a**3) / E * y

    def w(a):  # frequency of a^(3/2) phi
        return sqrt(mm + 3 * K / a**3 - 2.25 * (OL - OR / (3 * a**4)))

    N, y, p, rec = log(1e-7), 1.0, 0.0, None
    nrec = -log(1101)
    while True:
        a = exp(N)
        r = sqrt((mm + 3 * K / a**3) / e2(a))
        if rec is not None and r > 25:
            break
        h = min(0.01, 0.06 / r)
        if rec is None and N + h >= nrec:
            h = nrec - N
        y, p = rk4(f, N, y, p, h)
        N += h
        if rec is None and N >= nrec - 1e-12:
            rec = y * y
    a = exp(N)
    amp2 = y * y + ((p + 1.5 * y) * sqrt(e2(a)) / w(a))**2
    CACHE[m, K] = (rec, amp2 * a**3 * w(a) / w(1.0))
    return CACHE[m, K]


def K_of(c, C):
    return C * (c + F) * OB


def share(m, c, C, dv):
    return (m / H0EV)**2 * history(m, K_of(c, C))[1] * dv / (3 * C * OM)


def cmin(m, c, dv, x):
    lo, hi = 0.01, 20.0
    for _ in range(22):
        mid = sqrt(lo * hi)
        lo, hi = (mid, hi) if share(m, c, mid, dv) > x else (lo, mid)
    return sqrt(lo * hi)


def beta2max(c):
    return ETA_DUDPHI / (2 * (c + QE))


def fraction(m, c, C, dv, ff=1.0, clock=1.0, n=20000):
    """Uniform phase theta today; free fall (C phi/M)^2 = 2 C u, and |du/dt|."""
    U = dv * history(m, K_of(c, C))[1]
    wy = m / H0EV * H0Y
    hit = 0
    for i in range(n):
        th = pi * (i + 0.5) / n
        co = cos(th)
        if 2 * C * U * co * co <= beta2max(c) / ff and abs(2 * U * co * (wy * sin(th) + 1.5 * H0Y * co)) <= CLOCK / clock:
            hit += 1
    return hit / n


def safe(m, c, x):
    lo, hi = 1e-5, 0.05
    for _ in range(16):
        dv = sqrt(lo * hi)
        C = cmin(m, c, dv, x)
        U = dv * history(m, K_of(c, C))[1]
        ok = 2 * C * U <= beta2max(c) and m / H0EV * H0Y * U <= CLOCK * 1.001
        lo, hi = (dv, hi) if ok else (lo, dv)
    return sqrt(lo * hi)


# ---------------- plasma ----------------
ME, MMU, TNU = 0.51099895, 105.658, 2.0


def fermi(x):
    """(rho/T^4, (rho-3p)/T^4) per degree of freedom."""
    h, r, t = 0.1, 0.0, 0.0
    for j in range(1, 380):
        y = j * h
        E = sqrt(y * y + x * x)
        if E > 500:
            break
        q = y * y / (exp(E) + 1) * h / (2 * pi * pi)
        r += q * E
        t += q * x * x / E
    return r, t


TABLES = {}


def plasma(muons):
    """Rows (N, T, Sigma_e, Sigma_mu) from 250 MeV to 5 keV."""
    if muons in TABLES:
        return TABLES[muons]
    g0 = pi * pi / 15
    nu1 = 6 * fermi(0.0)[0]
    n, hi, lo = 1400, 250.0, 0.005
    rows, N, prev, ndec = [], 0.0, None, None
    for i in range(n + 1):
        T = hi * (lo / hi)**(i / n)
        re, te = fermi(ME / T)
        rm, tm = fermi(MMU / T) if muons else (0.0, 0.0)
        rho = g0 + 4 * (re + rm)
        s = 4 * g0 / 3 + 4 * (4 * re - te) / 3 + 4 * (4 * rm - tm) / 3
        coupled = T > TNU
        s_all = s + (4 * nu1 / 3 if coupled else 0.0)
        if prev:
            T0, s0, s0g, c0 = prev
            before = s0g if (c0 and not coupled) else s0
            N -= log(s_all * T**3 / (before * T0**3)) / 3
        if coupled:
            rnu = nu1
        else:
            if ndec is None:
                ndec = N + log(T)
            rnu = nu1 * (exp(ndec - N) / T)**4
        rows.append((N, T, 4 * te / (rho + rnu), 4 * tm / (rho + rnu)))
        prev = (T, s_all, s, coupled)
    TABLES[muons] = rows
    return rows


def bbn(c, C, muons=False):
    """u(T)/u_after for the table temperatures. q_e = q_mu = 1 + c. Field at rest at the start."""
    rows = plasma(muons)
    y, p = 1.0, 0.0
    hist = [(rows[0][1], 1.0)]
    for (N0, T0, se0, sm0), (N1, T1, se1, sm1) in zip(rows, rows[1:]):
        def f(N, y, p):
            w = (N - N0) / (N1 - N0)
            s = se0 + sm0 + w * (se1 + sm1 - se0 - sm0)
            return p, -(1 + s / 2) * p - 3 * C * (1 + c) * s * y
        k = int((N1 - N0) / 0.01) + 1
        h = (N1 - N0) / k
        for j in range(k):
            y, p = rk4(f, N0 + j * h, y, p, h)
        hist.append((T1, y * y))
    fin = (y + p)**2
    at = lambda T: min(hist, key=lambda r: abs(log(r[0] / T)))[1] / fin
    win = [u / fin for T, u in hist if 0.07 <= T <= 1.0]
    return at(1.0), at(0.7), at(0.07), min(win), max(win), sum(win) / len(win)


def helium_window(slope):
    mid = log(0.2458 / 0.2467) / slope
    sig = 0.0013 / 0.2458 / abs(slope)
    return mid - 1.96 * sig, mid + 1.96 * sig


def main():
    print("beta_max c=0 %.3g, c=2/7 %.3g" % (sqrt(beta2max(0)), sqrt(beta2max(2 / 7))))
    print("MICROSCOPE final: (1.5 + 2 sqrt(2.3^2+1.5^2)) e-15 / 2.833e-3 = %.3g"
          % ((1.5 + 2 * sqrt(2.3**2 + 1.5**2)) * 1e-15 / 2.833e-3))
    theirs = {("c=0", 0.0085): (11, 28, 79), ("c=2/7", 0.0085): (7, 17, 38),
              ("c=0", 0.003): (7, 18, 42), ("c=2/7", 0.003): (6, 14, 30)}
    safes = {"c=0": (0.164, 0.41, 0.94), "c=2/7": (0.079, 0.21, 0.49)}
    Cs = {}
    for x in (0.0085, 0.003):
        for name, c in CS:
            out = []
            for m in MASSES:
                C = cmin(m, c, 0.01, x)
                Cs.setdefault((name, x), []).append(C)
                out.append((C, fraction(m, c, C, 0.01), history(m, K_of(c, C))[0]))
            print(name, "x<=%g dv=1%%: C_min, pass %%, u_rec/u:" % x,
                  ", ".join("%.3g %.1f %.3f" % (C, 100 * f, r) for C, f, r in out))
            for (C, f, r), t in zip(out, theirs[name, x]):
                assert abs(100 * f - t) < 1.2, (100 * f, t)
    for name, c in CS:
        s = [100 * safe(m, c, 0.0085) for m in MASSES]
        print(name, "safe shift %:", ["%.3f" % v for v in s])
        for v, t in zip(s, safes[name]):
            assert abs(v / t - 1) < 0.03
    print("improvement needed for < 5 % at the worst window mass (x 0.85 %, dv 1 %)")
    for name, c in CS:
        for kind in ("ff", "clock"):
            def worst(k):
                out = 0.0
                for m in (MASSES[0], 1.2e-29, MASSES[1], 3e-29, MASSES[2]):
                    C = cmin(m, c, 0.01, 0.0085)
                    out = max(out, fraction(m, c, C, 0.01, n=4000, **{kind: k}))
                return out
            lo, hi = 1.0, 1000.0
            for _ in range(14):
                k = sqrt(lo * hi)
                lo, hi = (k, hi) if worst(k) >= 0.05 else (lo, k)
            print(name, kind, "x%.0f" % sqrt(lo * hi))
    print("nucleosynthesis: u(T)/u_after at 1, 0.7, 0.07 MeV; min and max over 0.07..1 MeV; [with muons: same min]")
    res = {}
    for x in (0.0085, 0.003):
        for name, c in CS:
            for m, C in zip(MASSES, Cs[name, x]):
                r = bbn(c, C)
                rm = bbn(c, C, muons=True)
                res[name, x, m] = (C, r, rm)
                print(name, x, "%.2g C=%.2f: %.2f %.2f %.2f | min %.2f max %.1f | mu: %.2f %.2f %.2f min %.2f"
                      % ((m, C) + r[:5] + rm[:4]))
    print("smallest shift in the epoch per 1 % frozen, and range of C")
    for x in (0.0085, 0.003):
        for name, c in CS:
            lows = [min(res[name, x, m][1][3], res[name, x, m][2][3]) for m in MASSES]
            print(name, x, "min over masses %.2f %%, max of minima %.2f %%" % (min(lows), max(lows)))
    print("scan of the minimum against C (no muons)")
    for name, c in CS:
        print(name, " ".join("%g:%.2f" % (C, bbn(c, C)[3]) for C in (0.25, 0.5, 0.7, 1, 1.2, 1.5, 2, 2.5, 3)))
    print("95 %% helium windows and largest frozen shift allowed (c=0), upper edge / smallest ratio")
    for slope in (-2.9, -2.6, -1.2):
        lo, hi = helium_window(slope)
        print(slope, "window %.2f to %.2f %%;" % (100 * lo, 100 * hi),
              " ".join("C=%.2f: %.2f %%" % (C, 100 * hi / bbn(0.0, C)[3]) for C in (0.25, 0.92, 1.16, 2.34, 3.03)))
    print("Feng +0.86 %:", " ".join("C=%.2f: %.2f %%" % (C, 0.86 / bbn(0.0, C)[3]) for C in (0.25, 0.92, 1.16, 2.34, 3.03)))
    print("self-consistent limit (C = least C for that shift), c=0, largest u(z=1100) %, masses 7.4e-30, 2e-29, 5.08e-29")
    for x, col in ((0.0085, "x 0.85 %"), (0.003, "x 0.3 %")):
        for label, hi in [("slope %g" % sl, helium_window(sl)[1]) for sl in (-2.9, -2.6, -1.2)] + [("Feng +0.86", 0.0086)]:
            out = []
            for i, m in enumerate(MASSES):
                per = Cs["c=0", x][i] / 0.01          # least C is proportional to the frozen shift
                a, b = 1e-4, 0.03
                for _ in range(14):
                    d = sqrt(a * b)
                    a, b = (d, b) if d * bbn(0.0, per * d)[3] <= hi else (a, d)
                out.append(100 * a * history(m, K_of(0.0, per * a))[0])
            print(col, label, ["%.2f" % v for v in out])
    print("all C from the least C (x 0.85 %) to 40: lowest ln(T) average of u(T)/u(z=1100) over 0.07..1 MeV")
    for name, c in CS:
        out = []
        for m, C in zip(MASSES, Cs[name, 0.0085]):
            best = 1e9
            while C < 40:
                best = min(best, bbn(c, C)[5] / history(m, K_of(c, C))[0])
                C *= 1.06
            out.append(best)
        print(name, ["%.2f" % v for v in out])
        assert min(out) > 2.0
    # galaxy: local baryon density about 0.1 Msun/pc^3, critical density 8.5e-27 kg/m^3
    over = 0.1 * 1.989e30 / 3.086e16**3 / 8.53e-27
    for name, c in CS:
        C = Cs[name, 0.0085][0]
        r = 3 * C * (c + QE) * over * H0EV**2 / MASSES[0]**2
        print(name, "rho_local/rho_crit %.2g: local induced m^2 / bare m^2 = %.3f; 6qC Phi(1e-6) = %.1g; "
              "Compton length %.2f Mpc" % (over, r, 6 * C * (c + QE) * 1e-6, HBAR * 2.998e8 / MASSES[0] / 3.086e22))
    print("PASS R496")


if __name__ == "__main__":
    main()
