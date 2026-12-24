"""R281 internal review: independent checks. Imports no R281 code and reads no live register.

Symbolic and interval checks, plus ordinary RK4 quadrature of the static balance equations
(floating point, not interval-validated). The ledger part reads the frozen R272 copy of 1394edc.
"""
import json
import math
from pathlib import Path

import sympy as sp
from mpmath import iv, mpf

HERE = Path(__file__).resolve().parent
EPS = 5.48579909065e-4 / 2          # m_e/(mu_e m_u), mu_e = 2

# ---- 1. bound of F02 A, rebuilt ----
x = sp.symbols("x", positive=True)
f = x * (2 * x**2 - 3) * sp.sqrt(1 + x**2) + 3 * sp.asinh(x)     # p/A
kin = 8 * x**3 * (sp.sqrt(1 + x**2) - 1) - f                      # u/A
assert sp.simplify(f.diff(x) - 8 * x**4 / sp.sqrt(1 + x**2)) == 0
# p = n d(u)/dn - u (cold gas), n ~ x^3
assert sp.simplify(x * kin.diff(x) / 3 - kin - f) == 0
h, q = f / (2 * x**4), kin / (8 * x**3)
assert sp.simplify(q.diff(x) - 3 * f / (8 * x**4)) == 0
assert sp.simplify((x * f.diff(x) - 4 * f).diff(x) - 8 * x**4 / (1 + x**2) ** sp.Rational(3, 2)) == 0
iv.dps = 40
val = lambda e, t: iv.mpf(str(sp.N(e.subs(x, t), 45)))
e_iv = iv.mpf(["0.000274", "0.000275"])
top = max(val(h, 16).b, ((1 + e_iv * val(q, 16)) ** (-iv.mpf(4) / 3)).b)
assert top < mpf("0.99620") and (iv.mpf("0.9962") ** (iv.mpf(3) / 2)).b < mpf("0.99431")
# the number is not sharp: the true supremum of p/(K rho^(4/3)) gives a lower bound on M
sup = max(float(sp.N(h.subs(x, t))) / (1 + EPS * float(sp.N(q.subs(x, t), 30))) ** (4 / 3)
          for t in range(5, 60))
assert 0.991 < sup < 0.993 and sup**1.5 < 0.989

# ---- 2. the source of the gravity equation for fast electrons ----
# u - 3p -> -8 x^3 A = -n m_e c^2 : the electron rest mass drops out of the total density
assert sp.limit((kin - 3 * f) / x**3, x, sp.oo) == -8
# leading n=3 structure with source (1-e) rho0 : rest mass M_* (1-e)^-3, gravitational M_* (1-e)^-2
e = sp.symbols("e", positive=True)
M0 = ((1 - e) ** 2) ** sp.Rational(-3, 2)          # M ~ G_eff^(-3/2), G_eff = (1-e)^2 G
assert sp.series((1 - e) * M0, e, 0, 2).removeO() == 1 + 2 * e


# ---- 3. quadrature of the full static equation (G=1, rest density x^3, c^2=1/eps) ----
def fg(t):
    s = math.sqrt(1 + t * t)
    fv = t * (2 * t * t - 3) * s + 3 * math.asinh(t)
    return fv, 8 * t**3 * (s - 1) - fv


def rk(rhs, r, v, step):
    while True:
        k1 = rhs(r, v)
        k2 = rhs(r + step / 2, [a + step / 2 * b for a, b in zip(v, k1)])
        k3 = rhs(r + step / 2, [a + step / 2 * b for a, b in zip(v, k2)])
        k4 = rhs(r + step, [a + step * b for a, b in zip(v, k3)])
        n = [a + step / 6 * (b + 2 * c + 2 * d + g) for a, b, c, d, g in zip(v, k1, k2, k3, k4)]
        if n[0] < 0:
            s = v[0] / (v[0] - n[0])
            return r + s * step, [a + s * (b - a) for a, b in zip(v, n)]
        r, v = r + step, n


def star(xc, eps, steps=6000):
    """Returns radius, gravitational mass, rest mass (both over the same units)."""
    def rhs(r, v):
        w, m, _ = v                              # w = sqrt(1+x^2) - 1
        t = math.sqrt(max((w + 1) ** 2 - 1, 0.0))
        fv, gv = fg(t)
        met = 1 - 2 * eps * m / r
        return [-(1 + eps * w) * (m + 4 * math.pi * r**3 * eps * fv / 8) / (r * r * met),
                4 * math.pi * r * r * (t**3 + eps * gv / 8),
                4 * math.pi * r * r * t**3 / math.sqrt(met)]
    step = 1.945 / xc / steps * 1.0
    r0 = step / 100
    ball = 4 * math.pi * r0**3 * xc**3 / 3
    r, v = rk(rhs, r0, [math.sqrt(1 + xc * xc) - 1, ball, ball], step)
    return r, v[1], v[2]


# n=3 data and first-order coefficients, own linearisation
def lin(r, s):
    th, v, th1, v1, ph, dph = s
    t = max(th, 0.0)
    return [-v / r**2, r * r * t**3, -(v1 + r**3 * t**4 + v * (4 * t + 8 * v / r)) / r**2,
            r * r * (3 * t * t * th1 + 3 * t**4), dph, -2 * dph / r - 3 * t * t * ph + 1.5 * t]


r0 = 1e-3
xi, s = rk(lin, r0, [1 - r0**2 / 6, r0**3 / 3, -5 * r0**2 / 3, r0**3, r0**2 / 4, r0 / 2], 2e-3)
om = s[1]
a = xi * xi * s[5] / om
beta = -s[3] / om / 4                       # deficit per eps*x
assert abs(om - 2.0182360) < 1e-5 and abs(a - 5.495) < 2e-3 and abs(beta - 2.9615) < 2e-3
MS = 4 * math.pi * om * (0.25 / math.pi) ** 1.5

# 3a. the constant +2 eps missing from the first-order formula
for xc in (20, 50):
    _, newt, _ = star(xc, 0.0)
    _, gr, rest = star(xc, 1e-6)
    const = (gr - newt) / newt / 1e-6 + beta * xc
    assert 1.6 < const < 2.05, (xc, const)          # tends to 2, not to 0
    assert rest > gr                                 # rest mass exceeds gravitational mass
# 3b. maximum at the physical eps
runs = {xc: star(xc, EPS) for xc in (19, 21, 23, 25, 28)}
best = max(runs, key=lambda k: runs[k][1])
assert best == 23
Mmax, Mrest = runs[best][1] / MS, runs[best][2] / MS
assert 0.9726 < Mmax < 0.9729 and Mmax < Mrest < 1
first_order = 1 - 3 * a ** (1 / 3) * (beta * EPS / 2) ** (2 / 3)
assert Mmax - first_order > 0.0015                  # 1.4166 against the first-round 1.414
corrected = first_order + 2 * EPS                   # second round: with the +2 eps term
assert 1.414 < corrected * 1.4563 < 1.416 and abs(Mmax * 1.4563 - corrected * 1.4563) < 0.003


# ---- second round: claims added in the corrected text ----
def dense(xc, eps):
    """Same equations, geometric steps from the centre (for a dense core)."""
    def rhs(r, v):
        w, m, _ = v
        t = math.sqrt(max((w + 1) ** 2 - 1, 0.0))
        fv, gv = fg(t)
        met = 1 - 2 * eps * m / r
        return [-(1 + eps * w) * (m + 4 * math.pi * r**3 * eps * fv / 8) / (r * r * met),
                4 * math.pi * r * r * (t**3 + eps * gv / 8),
                4 * math.pi * r * r * t**3 / math.sqrt(met)]
    r = 1e-4 / xc**2
    ball = 4 * math.pi * r**3 * xc**3 / 3
    v = [math.sqrt(1 + xc * xc) - 1, ball, ball]
    while True:
        step = min(0.002 * r, 1e-4)
        end, n = rk_one(rhs, r, v, step)
        if n[0] < 0:
            s = v[0] / (v[0] - n[0])
            return r + s * step, v[1] + s * (n[1] - v[1]), v[2] + s * (n[2] - v[2])
        r, v = end, n


def rk_one(rhs, r, v, step):
    k1 = rhs(r, v)
    k2 = rhs(r + step / 2, [a + step / 2 * b for a, b in zip(v, k1)])
    k3 = rhs(r + step / 2, [a + step / 2 * b for a, b in zip(v, k2)])
    k4 = rhs(r + step, [a + step * b for a, b in zip(v, k3)])
    return r + step, [a + step / 6 * (b + 2 * c + 2 * d + g) for a, b, c, d, g in zip(v, k1, k2, k3, k4)]


# "the rest mass is larger than M" is false for dense static stars
_, dm, dm0 = dense(100, EPS)
assert dm0 < dm < MS and (dm - dm0) / dm > 3e-5
# the finite-x radius is well below the n=3 radius xi1*alpha used for "about 1100 km"
radius23 = runs[23][0] / (math.sqrt(0.25 / math.pi) / 23)      # in Lane-Emden units
assert 5.9 < radius23 < 6.2 and radius23 / xi < 0.9
# a weak repulsion does not give a star above M_* at the physical eps
assert Mmax * (1 - 0.01) ** -1.5 < 1

# ---- 4. countermodels ----
# short-range repulsion p += K1 rho^2 (n=1): M = 4 pi^2 rho_c (K1/(2 pi G))^(3/2), unbounded in K1
r, rc, K1, G = sp.symbols("r rho_c K1 G", positive=True)
al = sp.sqrt(K1 / (2 * sp.pi * G))
u_ = r / al
rho = rc * sp.sin(u_) / u_
m = 4 * sp.pi * rc * al**3 * (sp.sin(u_) - u_ * sp.cos(u_))
assert sp.simplify(m.diff(r) - 4 * sp.pi * r**2 * rho) == 0
assert sp.simplify(2 * K1 * rho.diff(r) + G * m / r**2) == 0          # dp/dr = -G rho m / r^2
M1 = m.subs(r, sp.pi * al)
assert sp.simplify(M1 - 4 * sp.pi**2 * rc * al**3) == 0 and sp.limit(M1, K1, sp.oo) == sp.oo
# Lambda: at fixed Lambda, lambda ~ x^-3, the excess loses to a/x^2; lambda must be held fixed
X, L = sp.symbols("X L", positive=True)
assert sp.limit((6 * L / X**3) / (a / X**2), X, sp.oo) == 0

# ---- 5. price at entry level, frozen ledger ----
d = json.loads((HERE.parent / "R272/ledger-snapshot.json").read_text())
P, L_ = d["premises"], d["laws"]
used = {k for c in L_.values() for k, v in c["verdicts"].items() if v[0] != "REDUNDANT"}
graph = {"DIV": "ACT NBG", "SRE": "ACT MTO MET", "TOR": "MTO MET", "MET": "BLK LNK",
         "FLX": "SRE DIV MTO ORD DIM LOC FLT STA ZLA"}


def roots(k, seen=()):
    assert k not in seen, "loop"
    if k not in graph:
        return {k}
    return set().union(*(roots(p, (*seen, k)) for p in graph[k].split()))


gain = set().union(*(roots(k) for k in "MTO NBG ORD LOC DIV SRE MET TOR MIN ZLA STA".split()))
assert gain <= used and not gain & set(graph) and "FLX" not in roots("FLX") and "SRC" not in roots("FLX")
assert sorted(c for c, v in L_.items() if "FLX" in v["verdicts"]) == ["FR08", "FR27", "FR34"]
assert P["FLX"]["class"] == "law" and P["SRM"]["class"] == "domain"
assert L_["FR34"]["verdicts"]["FLX"][0] == "NEEDED"

print("PASS R281 review: sup ratio %.5f; a=%.3f beta=%.3f; first order without 2eps %.5f M_*, with it %.5f, quadrature %.5f M_* "
      "(rest mass %.5f) at x=%d" % (sup, a, beta, first_order, corrected, Mmax, Mrest, best))
