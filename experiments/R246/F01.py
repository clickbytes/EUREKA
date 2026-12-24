"""R246 F01: horizon temperature. Units hbar = c = k = 1."""
import sympy as sp

x, T = sp.symbols("x T", real=True)
a1, a2, a3, a4 = sp.symbols("a1 a2 a3 a4", real=True)
a1 = sp.Symbol("a1", positive=True)

# Conformal gauge ds^2 = -f du dv, u = t - r*, rho = ln(f)/2, d/du = -(f/2) d/dr.
r = sp.Symbol("r")
F = sp.Function("f")(r)
rho = sp.log(F) / 2
D = lambda y: -F / 2 * sp.diff(y, r)
Tuu_state_free = -(D(rho) ** 2 - D(D(rho))) / (12 * sp.pi)
formula = (2 * F * F.diff(r, 2) - F.diff(r) ** 2) / (192 * sp.pi)
assert sp.simplify(Tuu_state_free - formula) == 0

# A thermal state adds pi T^2/12. Near a simple zero, x = r - r_h.
f = a1 * x + a2 * x**2 + a3 * x**3 + a4 * x**4
Tuu = sp.pi * T**2 / 12 + (2 * f * f.diff(x, 2) - f.diff(x) ** 2) / (192 * sp.pi)
TH = a1 / (4 * sp.pi)
assert sp.simplify(Tuu.subs(x, 0).subs(T, TH)) == 0
assert sp.simplify(sp.diff(Tuu, x).subs(x, 0)) == 0          # so Tuu = O(f^2) at T_H
assert sp.solve(Tuu.subs(x, 0), T) in ([a1 / (4 * sp.pi)], [-a1 / (4 * sp.pi), a1 / (4 * sp.pi)])
# negative controls: T = 2 T_H and the Boulware value T = 0 are singular (Tuu != 0 where f = 0)
assert sp.simplify(Tuu.subs(x, 0).subs(T, 2 * TH)) != 0
assert Tuu.subs(x, 0).subs(T, 0) != 0

# Schwarzschild, G = 1: T = 1/(8 pi M)
M = sp.Symbol("M", positive=True)
fs = 1 - 2 * M / r
assert sp.simplify(fs.diff(r).subs(r, 2 * M) / (4 * sp.pi) - 1 / (8 * sp.pi * M)) == 0

# Euclidean regularity: rho = 2 sqrt(x/a1) gives f = a1^2 rho^2/4 to leading order
p = sp.Symbol("p", positive=True)
xp = a1 * p**2 / 4
assert sp.simplify((a1 * xp) - a1**2 * p**2 / 4) == 0
assert sp.simplify(2 * sp.pi / (a1 / 2) - 4 * sp.pi / a1) == 0

# Two horizons with unequal |f'|: f = (r-1)(3-r)/r^2 has no common temperature
h = (r - 1) * (3 - r) / r**2
k1, k2 = abs(h.diff(r).subs(r, 1)), abs(h.diff(r).subs(r, 3))
assert (k1, k2) == (2, sp.Rational(2, 9))
print("PASS F01")
