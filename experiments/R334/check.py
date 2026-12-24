#!/usr/bin/env python3
"""R334 exact checks. Units 8 pi G = 1, H0 = 1."""
import math
import sympy as sp

t, s, k, K, P, lam, ac, X, x, V0 = sp.symbols("t s k K P lam a_c X x V0", positive=True)
a = sp.Function("a")(t)

# F01 identity: a^3 R = 6 (d(a^2 a')/dt + a (k - a'^2))
R = 6 * (a.diff(t, 2) / a + a.diff(t)**2 / a**2 + k / a**2)
assert sp.simplify(a**3 * R - 6 * ((a**2 * a.diff(t)).diff(t) + a * (k - a.diff(t)**2))) == 0

# power-law end a = s^p: a^3 R = 6 p (2p-1) s^(3p-2)
p = sp.symbols("p", positive=True)
ap = s**p
a3R = ap**3 * 6 * (ap.diff(s, 2) / ap + ap.diff(s)**2 / ap**2)
assert sp.simplify(a3R - 6 * p * (2 * p - 1) * s**(3 * p - 2)) == 0

# kinetic end: a^3 = 3 K s, u = P/a^3, P = sqrt(6) K
ak = (3 * K * s)**sp.Rational(1, 3)
u = sp.sqrt(6) * K / ak**3
assert sp.simplify((ak.diff(s) / ak)**2 - u**2 / 6) == 0          # Friedmann
assert sp.simplify(ak**3 * (-u**2) + 2 * K / s) == 0               # a^3 R = -2K/s
assert sp.simplify(ak**2 * ak.diff(s) - K) == 0                    # end term stays finite
assert sp.simplify(ak * ak.diff(s)**2 - K**2 / ak**3) == 0
# density cut rho = 3 K^2 / a^6 = 3 X gives a_c = (K^2/X)^(1/6)
acut = (K**2 / X)**sp.Rational(1, 6)
assert sp.simplify(3 * K**2 / acut**6 - 3 * X) == 0

# F01 ekpyrotic end: V = -V0 exp(-lam phi), lam^2 > 6
q = 2 / lam**2
phi_u = 2 / (lam * s)
H = q / s
V = 2 * (6 - lam**2) / (lam**4 * s**2)
assert sp.simplify(3 * H**2 - phi_u**2 / 2 - V) == 0               # Friedmann
assert sp.simplify(phi_u.diff(s) + 3 * H * phi_u + (-lam * V)) == 0  # field eq, V' = -lam V
assert sp.simplify(-phi_u**2 + 4 * V - 6 * q * (2 * q - 1) / s**2) == 0

# F03 flat system with exponential potential: dx/dN = (1-x^2)(sqrt(3/2) lam - 3x)
f = (1 - x**2) * (sp.sqrt(sp.Rational(3, 2)) * lam - 3 * x)
xs = lam / sp.sqrt(6)
assert sp.simplify(f.subs(x, xs)) == 0
for L in (3, 5):  # lam > sqrt 6: N -> -infinity is stable where df/dx > 0
    d = lambda v: float(sp.diff(f, x).subs({x: v, lam: L}))
    assert d(L / math.sqrt(6)) > 0 and d(-1) > 0 and d(1) < 0

# F03 field equation as a conservation law: (a^3 u)' = -a^3 V'
uu = sp.Function("u")(t)
dV = sp.Function("dV")(t)
udot = -3 * a.diff(t) / a * uu - dV
assert sp.simplify((a**3 * uu).diff(t).subs(uu.diff(t), udot) + a**3 * dV) == 0

# F02 / F04 numbers
Om, Or = 0.315, 9.2e-5
def g(y):  # a^2 E(a)
    return math.sqrt(Om * y + Or + (1 - Om - Or) * y**4)
n = 20000
c = sum((1 if i in (0, n) else (4 if i % 2 else 2)) * g(i / n) for i in range(n + 1)) / (3 * n)
assert abs(c - 0.48325) < 2e-4
X1, X2 = 1e60, 6e122   # X2: Planck/critical density today, from memory
slope = math.log(X2 / X1) / 6
assert abs(slope - 24.09) < 0.01
assert abs(c / slope - 0.0201) < 2e-4
D = lambda kk, xx: kk * math.log(xx / kk**2) / 6
assert abs(D(1, X1) - 23.03) < 0.01 and abs(D(1, X2) - 47.12) < 0.01

# corrections after review: c over the class, bang bound, exact free-field example
def past(Om, neg=False):
    ode = 1 - Om - Or
    def h(y):
        m = Om * y + Or
        if neg and y < 0.15:
            m *= 0.99
        extra = ode * y**4
        if neg and y < 0.5:
            extra = 0.0 if y < 0.15 else -2 * ode * y**4
        return math.sqrt(m + extra)
    return sum(h((i + 0.5) / n) for i in range(n)) / n
assert all(past(o, f) >= 0.45 for o in (0.29, 0.315, 0.345) for f in (False, True))
ab = 3.8e-4
assert abs((Om / ab**3 + Or / ab**4) / 1e10 - 1) < 0.05
assert math.sqrt(0.01 * 3e10 * ab**6 / 3) < 1e-6
y, am, eps = sp.symbols("y a_m eps", positive=True)
# eps * int a dt over a free-field closed history, y = (a/a_m)^4
G = 2 * sp.sqrt(eps) * am**2 * sp.integrate(1 / (4 * sp.sqrt(1 - y)), (y, 0, 1))
assert sp.simplify(G - sp.sqrt(eps) * am**2) == 0

# negative control: the kinetic end integral is NOT finite (grows with the cut)
J = sp.integrate(ak**3 * (-u**2), (s, ac, 1))
assert sp.limit(J, ac, 0, "+") == -sp.oo
# and a dust end is finite
assert sp.integrate((s**sp.Rational(2, 3))**3 * sp.Rational(4, 3) / s**2, (s, 0, 1)) == sp.Rational(4, 3)
print("PASS R334")
