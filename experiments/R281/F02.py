"""R281 F02: the limit with the full equation of support."""
import math, sys
from pathlib import Path
import sympy as sp
from mpmath import iv, mpf
sys.path.insert(0, str(Path(__file__).parent))
from common import EPS, chandrasekhar_mass, coefficients, scales, G, C, MSUN

# 1. Einstein with Lambda, static sphere: mass equation and support equation
r, th, c, g_, Lam = sp.symbols("r theta c G Lambda", real=True)
m, phi, P, rho = (sp.Function(n)(r) for n in ("m", "phi", "P", "rho"))
t, ph = sp.symbols("t varphi")
X = [t, r, th, ph]
f = 1 - 2 * g_ * m / (r * c**2) - Lam * r**2 / 3
met = sp.diag(-sp.exp(2 * phi) * c**2, 1 / f, r**2, r**2 * sp.sin(th) ** 2)
inv = met.inv()
Gm = [[[sp.simplify(sum(inv[a, d] * (met[d, b].diff(X[e]) + met[d, e].diff(X[b]) - met[b, e].diff(X[d]))
        for d in range(4)) / 2) for e in range(4)] for b in range(4)] for a in range(4)]
Ric = sp.Matrix(4, 4, lambda b, e: sp.simplify(sum(Gm[a][b][e].diff(X[a]) - Gm[a][b][a].diff(X[e]) +
      sum(Gm[a][a][d] * Gm[d][b][e] - Gm[a][e][d] * Gm[d][b][a] for d in range(4)) for a in range(4))))
R = sum(inv[a, a] * Ric[a, a] for a in range(4))
Ein = [sp.simplify(inv[a, a] * Ric[a, a] - R / 2 + Lam) for a in range(4)]
kap = 8 * sp.pi * g_ / c**4
assert sp.simplify(Ein[0] - kap * (-rho * c**2) - (-2 * g_ / (c**2 * r**2)) * (m.diff(r) - 4 * sp.pi * r**2 * rho)) == 0
dphi = sp.solve(Ein[1] - kap * P, phi.diff(r))[0]
want = (g_ * m + 4 * sp.pi * g_ * r**3 * P / c**2 - Lam * r**3 * c**2 / 3) / (r**2 * c**2 * f)
assert sp.simplify(dphi - want) == 0

# 2. rigorous bound: P <= (1-d0) K rho_tot^(4/3)
x = sp.symbols("x", positive=True)
fx = x * (2 * x**2 - 3) * sp.sqrt(x**2 + 1) + 3 * sp.asinh(x)
gx = 8 * x**3 * (sp.sqrt(1 + x**2) - 1) - fx
assert sp.simplify(sp.diff(fx, x) - 8 * x**4 / sp.sqrt(1 + x**2)) == 0
assert sp.simplify(sp.diff(gx, x) - 24 * x**2 * (sp.sqrt(1 + x**2) - 1)) == 0
h = fx / (2 * x**4)          # P/(K rho0^(4/3)), increasing
q = gx / (8 * x**3)          # u/(eps rho0 c^2), increasing
assert sp.simplify(sp.diff(h, x) - (x * sp.diff(fx, x) - 4 * fx) / (2 * x**5)) == 0
assert sp.simplify(sp.diff(x * sp.diff(fx, x) - 4 * fx, x) - 8 * x**4 / (1 + x**2) ** sp.Rational(3, 2)) == 0
assert sp.simplify(sp.diff(q, x) - 3 * fx / (8 * x**4)) == 0
iv.dps = 40
x0 = iv.mpf(16)
s = iv.sqrt(1 + x0**2)
F = x0 * (2 * x0**2 - 3) * s + 3 * iv.log(x0 + s)
H = F / (2 * x0**4)
Q = (8 * x0**3 * (s - 1) - F) / (8 * x0**3)
eps = iv.mpf(["0.000274", "0.000275"])
other = (1 + eps * Q) ** (-iv.mpf(4) / 3)
top = max(H.b, other.b)                  # ratio <= h(x0) below x0, <= (1+eps q(x0))^-4/3 above
assert top < mpf("0.99620")
bound = iv.mpf("0.99620") ** (iv.mpf(3) / 2)
assert bound.b < mpf("0.99431")
assert iv.mpf("0.273e-3").b < EPS < iv.mpf("0.276e-3").a

# the electron rest mass drops out of the total density for fast electrons: u - 3p -> -8 x^3 A
assert sp.limit((gx - 3 * fx) / x**3, x, sp.oo) == -8
# pull on rest mass (1-e)^2 G; thresholds: rest mass (1-e)^-3, gravitational (1-e)^-2
e = sp.symbols("e", positive=True)
M0 = ((1 - e) ** 2) ** sp.Rational(-3, 2)
assert sp.series(M0, e, 0, 2).removeO() == 1 + 3 * e
assert sp.series((1 - e) * M0, e, 0, 2).removeO() == 1 + 2 * e

# 3. leading-order expansion
k = coefficients()
assert abs(k["kappa"] - 0.918294) < 2e-5          # Shapiro-Teukolsky coefficient
for xc, tol in ((50, 0.05), (100, 0.02), (200, 0.01)):
    num = (1 - chandrasekhar_mass(xc)) * xc**2
    assert abs(num - k["a"]) < tol * k["a"] * 2, (xc, num)
assert 23 < k["x_max"] < 25 and 0.028 < k["deficit"] < 0.030
b, K, Mstar = scales()
rho_c = b * k["x_max"] ** 3
R = k["xi"] * math.sqrt(K / (math.pi * G)) * rho_c ** (-1 / 3)
Mm = Mstar * (1 + 2 * EPS - k["deficit"])
assert 1.455 < Mstar / MSUN < 1.458 and 1.414 < Mm / MSUN < 1.416
assert 2.5e13 < rho_c < 2.8e13 and 0.9e6 < R < 1.2e6
assert 1 + 2 * EPS - k["deficit"] < float(bound.a)          # estimate respects the rigorous bound
print("PASS F02: M<0.99431 M_*; a=%.3f beta=%.3f x=%.1f M=%.4f Msun rho=%.2e kg/m3 R=%.0f km C=%.2e"
      % (k["a"], k["beta"], k["x_max"], Mm / MSUN, rho_c, R / 1e3, G * Mm / (R * C**2)))
