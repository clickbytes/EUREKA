"""R492: all tests of the quadratic field at once (row N12). Pure Python.

u = ln(v / Lambda_QCD) = C phi^2 / (2 M^2), V = m^2 phi^2 / 2, C > 0, homogeneous field.
dv is the value of u frozen after e+- annihilation. Field history (with the mass induced by matter) from
R486/quadratic_medium.py. Today phi/phi_ini = A cos(theta); theta uniform is a statement of ignorance.
x = Omega_phi / Omega_m is the field's share of matter; C_min is the least C with x <= x_max.
x_max may be a number or a function of the mass; dv is an argument everywhere.
"""
import os, sys
from functools import lru_cache
from math import sqrt, sin, cos, asin, pi, log

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "R486"))
import quadratic_medium as qm

H0 = qm.H0_PER_YEAR                       # per year
HEV = qm.H0_EV
OM = qm.OMEGA_M

# ---- inputs -----------------------------------------------------------------------------------------
N2 = 2.5e-12                              # MICROSCOPE, as du/dPhi (R454)
CLOCK = 1.04e-16                          # per year, N5
OKLO, OKLO_DT = 4e-9, 1.8e9               # |Delta u|, years (u, d only; alpha fixed)
QSO, QSO_Z = 5.0e-6, 4.2                  # H2 quasars (R436: the paper says < 5e-6)
METH, METH_Z = 4.2e-7, 0.886              # methanol (Kanekar et al., via R455)
F_UD, F_S = 0.048, 0.10                   # baryon weight without / with strange
Q_E, Q_SUN = 0.081, 0.053                 # source charges, u, d with binding
XMAX = (0.0085, 0.003, 0.03)                # base (R490), strict (R490), old STO figure
DVS = (0.01, 0.003, 0.001, 0.0001)
EDGES = (qm.M_LOW, qm.M_HIGH)             # N12 window of the free field
CS = {"c=0": 0.0, "c=2/7": 2 / 7}


def Q(A, Z):
    """Damour-Donoghue light-quark charge of a nucleus (as in R483)."""
    return (0.093 - 0.036 * A**(-1 / 3) - 0.020 * ((A - 2 * Z) / A)**2 - 1.4e-4 * Z * (Z - 1) / A**(4 / 3)
            + 0.0017 * (A - 2 * Z) / A + 5.5e-4 * Z / A)


SUN_TESTS = ((abs(Q(9, 4) - Q(47.9, 22)), abs(-3.1e-13) + 2 * 4.7e-13),       # Be-Ti
             (abs(Q(9, 4) - Q(27, 13)), abs(1.12e-13) + 2 * 1.03e-13))        # Be-Al, Ross et al. 2026


class V:
    """A variant: baryon weight f, dark matter following Lambda or blind, induced mass on or off."""
    def __init__(self, c, f=F_UD, dark=False, induced=True, ff=1.0, clock=1.0, oklo=True, rec=False, oklo_limit=OKLO):
        self.rec = rec                                          # True: dv is u(z = 1100), not the frozen value
        self.c, self.f, self.dark, self.induced = c, f, dark, induced
        self.ff, self.clock, self.oklo = ff, clock, oklo        # ff, clock: improvement factors
        self.oklo_limit = oklo_limit

    def K(self, C):
        return qm.matter_coupling(self.c, C, f=self.f, dark=self.dark) if self.induced else 0.0

    def beta2max(self):
        """Largest (C phi / M)^2 allowed by free fall today."""
        extra = self.f - F_UD                                   # strange raises every source charge alike
        qe, qs = self.c + Q_E + extra, self.c + Q_SUN + extra
        earth = N2 / (2 * qe)
        sun = min(lim / (2 * qs * dq) for dq, lim in SUN_TESTS)
        return min(earth, sun) / self.ff


@lru_cache(maxsize=None)
def evo(m, K):
    """(u(z = 1100) / dv, amplitude^2 of phi / phi_ini today)."""
    return qm.evolve(m, K)


def frozen(m, C, dv, v):
    return dv / evo(m, v.K(C))[0] if v.rec else dv


def share(m, C, dv, v):
    """Omega_phi / Omega_m today (late-time a^-3 density), with the induced mass in the history."""
    return (m / HEV)**2 * evo(m, v.K(C))[1] * frozen(m, C, dv, v) / (3 * C * OM)


@lru_cache(maxsize=None)
def _cmin(m, dv, x, c, f, dark, induced, rec):
    """Least C with share <= x, solved with the induced mass (which lowers the share, so the free-field C
    is an upper start)."""
    v = V(c, f, dark, induced, rec=rec)
    free = (m / HEV)**2 * evo(m, 0.0)[1] * dv / (3 * OM * x)
    if rec:
        free /= evo(m, 0.0)[0]
    if not induced:
        return free
    g = lambda C: log(share(m, C, dv, v) / x)
    hi, gh = free, g(free)
    while gh > 0:                                              # only possible for rec=True
        hi *= 1.3
        gh = g(hi)
        if hi > 100 * free:
            raise ValueError("no C")
    lo, gl = hi, gh
    while gl <= 0:
        hi, gh = lo, gl
        lo /= 1.25
        gl = g(lo)
    side = 0
    for _ in range(40):                                        # Illinois false position in ln C
        n = log(lo) - gl * (log(hi) - log(lo)) / (gh - gl)
        C = 2.718281828459045**n
        gc = g(C)
        if abs(gc) < 1e-4:
            return C
        if gc > 0:
            lo, gl = C, gc
            gh = gh / 2 if side == 1 else gh
            side = 1
        else:
            hi, gh = C, gc
            gl = gl / 2 if side == -1 else gl
            side = -1
    return hi


def c_min(m, dv, xmax, v):
    x = xmax(m) if callable(xmax) else xmax
    return _cmin(m, dv, x, v.c, v.f, v.dark, v.induced, v.rec)


@lru_cache(maxsize=None)
def past():
    """a at OKLO_DT years ago."""
    a, t = 1.0, 0.0
    while True:
        h = 1e-4
        am = a - h / 2
        dt = h / (am * H0 * sqrt(qm._e2(am)))
        if t + dt >= OKLO_DT:
            return a - h * (OKLO_DT - t) / dt
        a, t = a - h, t + dt


def p_cos2(X):
    """Fraction of uniform phases with cos^2 <= X."""
    return 0.0 if X <= 0 else 1.0 if X >= 1 else 2 / pi * asin(sqrt(X))


def passing(m, C, dv, v, n=400):
    """Fraction of phases passing (a)-(d), and the largest |du/dt| / 1.04e-16 among them.
    The share (e) is met by choosing C >= C_min. Past phases are taken independent of today's."""
    A2 = evo(m, v.K(C))[1]
    dv = frozen(m, C, dv, v)
    b2 = v.beta2max()
    Y = b2 / (2 * C * dv * A2)                                 # cos^2(theta) <= Y
    half = pi / 2 if Y >= 1 else asin(sqrt(Y))                 # |theta - pi/2| <= half
    w, ap = m / HEV * H0, past()
    total, dmax = 0.0, 0.0
    env = lambda z: dv * A2 * (1 + z)**3
    for i in range(2 * n + 1):                                 # end points included (trapezoid)
        th = pi / 2 - half + half * i / n
        co, si = cos(th), sin(th)
        rate = abs(2 * dv * A2 * co * (w * si + 1.5 * H0 * co))
        if rate > CLOCK / v.clock * (1 + 1e-12):
            continue
        u0 = dv * A2 * co * co
        p = 1.0
        if v.oklo:
            up = dv * A2 / ap**3
            p *= p_cos2((u0 + v.oklo_limit) / up) - p_cos2((u0 - v.oklo_limit) / up)
        for z, lim in ((QSO_Z, QSO), (METH_Z, METH)):          # phase at the absorber independent
            e = env(z)
            if e + u0 > lim:
                p *= p_cos2((u0 + lim) / e) - p_cos2((u0 - lim) / e)
        if p > 0:
            dmax = max(dmax, rate / CLOCK)
        total += p * (0.5 if i in (0, 2 * n) else 1.0)
    return total / (2 * n) * (2 * half / pi), dmax


def at_cmin(m, dv, xmax, v, n=200):
    C = c_min(m, dv, xmax, v)
    f, d = passing(m, C, dv, v, n)
    return C, f, d


def bisect_log(cond, lo, hi, it=22):
    """cond(lo) False, cond(hi) True."""
    for _ in range(it):
        mid = sqrt(lo * hi)
        lo, hi = (lo, mid) if cond(mid) else (mid, hi)
    return sqrt(lo * hi)


GRID = tuple(1e-30 * 100**(i / 12) for i in range(13))


def half_window(dv, xmax, v, level=0.5):
    """Intervals of m in [1e-30, 1e-28] where at least `level` of phases pass, at C_min."""
    ok = lambda m: at_cmin(m, dv, xmax, v, 40)[1] >= level
    flags = [ok(m) for m in GRID]
    out, start = [], GRID[0] if flags[0] else None
    for i in range(1, len(GRID)):
        if flags[i] != flags[i - 1]:
            if flags[i]:
                start = bisect_log(ok, GRID[i - 1], GRID[i], 8)
            else:
                out.append((start, bisect_log(lambda m: not ok(m), GRID[i - 1], GRID[i], 8)))
                start = None
    if start is not None:
        out.append((start, GRID[-1]))
    return out


def safe_shift(m, xmax, v):
    """Largest dv at which every phase passes (C = C_min). Returns dv."""
    def bad(dv):
        return at_cmin(m, dv, xmax, v, 60)[1] < 1 - 1e-9
    if not bad(0.03):
        return float("inf")                                    # above 3 %: not searched
    return bisect_log(bad, 1e-6, 0.03, 14)


def window_max(dv, xmax, v):
    ms = [EDGES[0] * (EDGES[1] / EDGES[0])**(i / 8) for i in range(9)]
    return max(at_cmin(m, dv, xmax, v, 60)[1] for m in ms)


def improvement(kind, dv, x, c, f=F_UD, dark=False, level=0.05):
    """Factor on one measurement that leaves less than `level` of phases everywhere in the N12 window."""
    def done(k):
        v = V(c, f, dark, ff=k if kind == "free fall" else 1.0, clock=k if kind == "clocks" else 1.0)
        xx = x / k if kind == "share" else x
        return window_max(dv, xx, v) < level
    if done(1.0):
        return 1.0
    lo = 1.0
    for _ in range(9):
        hi = lo * 3
        try:
            if done(hi):
                return bisect_log(done, lo, hi, 7)
        except ValueError:
            return None
        lo = hi
    return None


def fmt_m(m):
    return "%.2g" % m


def main():
    print("past scale factor %.4f (z = %.3f)" % (past(), 1 / past() - 1))
    print("Sun-test beta^2 limits / Earth (u,d):", {k: "%.1f" % (min(l / (2 * (c + Q_SUN) * d) for d, l in SUN_TESTS)
          / (N2 / (2 * (c + Q_E)))) for k, c in CS.items()})
    masses = (1e-30, 2e-30, 4e-30, qm.M_LOW, 1e-29, 2e-29, 3e-29, qm.M_HIGH, 1e-28)
    for name, c in CS.items():
        v = V(c)
        for x in XMAX:
            print("\n## %s  x_max=%g  (f=0.048, dark matter blind)" % (name, x))
            print("m | dv | C_min | pass | pass no Oklo | drift/N5 | u_rec/dv | BBN sigma D, He")
            for dv in DVS:
                for m in masses:
                    C, fr, d = at_cmin(m, dv, x, v)
                    no = passing(m, C, dv, V(c, oklo=False), 200)[0]
                    r = qm.annihilation_ratio(c, round(C, 3), (qm.T_DEUTERIUM_MEV, qm.T_FREEZE_MEV))
                    print("%s | %g | %.4g | %.4f | %.4f | %.3f | %.3f | %.2f, %.2f" % (
                        fmt_m(m), dv, C, fr, no, d, evo(m, v.K(C))[0],
                        qm.window_sigma(dv * r[0]), qm.window_sigma(dv * r[1])))
    print("\n## variants, dv = 1 % and 0.3 %: pass fraction / drift at m = 7.4e-30, 2e-29, 5.08e-29")
    for name, c in CS.items():
        vs = [("base", V(c)), ("strange", V(c, f=F_S))]
        if c:
            vs += [("dm", V(c, dark=True)), ("dm+strange", V(c, f=F_S, dark=True))]
        for label, v in vs:
            for x in XMAX:
                for dv in (0.01, 0.003):
                    row = [at_cmin(m, dv, x, v) for m in (qm.M_LOW, 2e-29, qm.M_HIGH)]
                    print(name, label, x, dv, " ".join("C=%.3g:%.4f/%.3f" % r for r in row))
    print("\n## Oklo limit 30 times stronger (strange-quark model in R309): pass, x_max = 0.85 %, m = 7.4e-30, 2e-29, 5.08e-29")
    for name, c in CS.items():
        for dv in (0.01, 0.003):
            print(name, dv, " ".join("%.4f" % at_cmin(m, dv, 0.0085, V(c, oklo_limit=OKLO / 30))[1]
                                     for m in (qm.M_LOW, 2e-29, qm.M_HIGH)))
    print("\n## dv meant at z = 1100 (not frozen): C_min / pass / drift, masses 7.4e-30, 2e-29, 5.08e-29")
    for name, c in CS.items():
        for x in XMAX:
            for dv in (0.01, 0.003):
                row = [at_cmin(m, dv, x, V(c, rec=True)) for m in (qm.M_LOW, 2e-29, qm.M_HIGH)]
                print(name, x, dv, " ".join("C=%.3g:%.4f/%.3f" % r for r in row))
    print("\n## C above C_min (dv = 1 %, x_max = 0.85 %, base): C factor: pass (u_rec/dv)")
    for name, c in CS.items():
        v = V(c)
        for m in (qm.M_LOW, 2e-29, qm.M_HIGH):
            C0 = c_min(m, 0.01, 0.0085, v)
            print(name, fmt_m(m), " ".join("x%g: %.3f (%.3f)" % (k, passing(m, k * C0, 0.01, v, 200)[0],
                  evo(m, v.K(k * C0))[0]) for k in (1, 3, 10, 30, 100)))
    print("\n## largest drift / N5 after all tests, maximum over 25 masses 1e-30..1e-28 and over the N12 window")
    for name, c in CS.items():
        for x in XMAX:
            for dv in DVS:
                rows = [(at_cmin(m, dv, x, V(c), 100)[2], m) for m in GRID]
                win = [r for r in rows if EDGES[0] <= r[1] <= EDGES[1]]
                win += [(at_cmin(m, dv, x, V(c), 100)[2], m) for m in EDGES]
                print(name, x, dv, "all %.3f at %.2g; window %.3f at %.2g" % (max(rows) + max(win)))
    print("\n## mass intervals with at least half / all phases passing")
    for name, c in CS.items():
        for x in XMAX:
            for dv in DVS:
                for lv in (0.5, 1 - 1e-9):
                    w = half_window(dv, x, V(c), lv)
                    print(name, x, dv, "half" if lv == 0.5 else "all ",
                          ", ".join("%.3g..%.3g" % iv for iv in w) or "none")
    print("\n## safe shift dv(m): every phase passes")
    for name, c in CS.items():
        for x in XMAX:
            print(name, x, " ".join("%s:%.3g%%" % (fmt_m(m), 100 * safe_shift(m, x, V(c))) for m in masses))
            print(name, x, "strange", " ".join("%s:%.3g%%" % (fmt_m(m), 100 * safe_shift(m, x, V(c, f=F_S)))
                  for m in (qm.M_LOW, 2e-29, qm.M_HIGH)))
    print("\n## improvement needed to leave < 5 % everywhere in the N12 window")
    for name, c in CS.items():
        for x in XMAX:
            for dv in (0.01, 0.003):
                out = []
                for k in ("free fall", "clocks", "share"):
                    f = improvement(k, dv, x, c)
                    out.append("%s %s" % (k, "not reached" if f is None else "x%.3g" % f))
                print(name, x, dv, "now max %.3f;" % window_max(dv, x, V(c)), "; ".join(out))
    print("\n## own effect of the source, (m_x R)^2 = 6 (c+f) C GM/R, C = C_min(7.4e-30, 1 %, 0.3 %)")
    for name, c in CS.items():
        C = c_min(qm.M_LOW, 0.01, 0.003, V(c))
        for body, phi in (("Earth", 6.96e-10), ("Sun", 2.12e-6)):
            print(name, body, "C=%.2f %.2e" % (C, 6 * (c + F_UD) * C * phi))


if __name__ == "__main__":
    main()
