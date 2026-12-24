"""R281 F05: countermodels for the restated claim."""
import math, sys
from pathlib import Path
import sympy as sp
sys.path.insert(0, str(Path(__file__).parent))
from common import lane_emden, integrate

s = lane_emden()
xi, om = s["xi"], s["om"]
# ZLA: d(mass integral)/d lambda = xi1^3/3 - 2 xi1 I1/om = xi1 J4/(3 om) > 0
assert abs(s["I1"] - (om * xi**2 / 6 - s["J4"] / 6)) < 1e-5
slope = xi * s["J4"] / (3 * om)
assert abs(slope - (xi**3 / 3 - 2 * xi * s["I1"] / om)) < 1e-4
lam = 1e-3
fd = (lane_emden(lam=lam)["om"] - om) / lam
assert slope > 12 and abs(fd - slope) < 0.02 * slope, (fd, slope)
# KRE: non-relativistic electrons, M/M_* = (om32/om) (x/2)^(3/2)
def rhs(x, v):
    T = max(v[0], 0.0)
    return [-v[1] / x**2, T**1.5 * x * x]
_, v = integrate(rhs, 1e-4, [1.0, 1e-12 / 3], 1e-3)
om32 = v[1]
assert abs(om32 - 2.7140) < 1e-3
x = 2 * (2 * om / om32) ** (2 / 3)
assert abs(om32 / om * (x / 2) ** 1.5 - 2) < 1e-12 and 2.5 < x < 3.5
# XCL, FXC, NOF, NMG: scaling of the threshold M ~ K^(3/2), K ~ g^(-1/3) mu^(-4/3)
g, mu, k, bb = sp.symbols("g mu k b", positive=True)
M = (g ** sp.Rational(-1, 3) * mu ** sp.Rational(-4, 3)) ** sp.Rational(3, 2)
assert sp.simplify(M.subs(g, 4) / M.subs(g, 2) - 1 / sp.sqrt(2)) == 0
assert sp.simplify(M.subs(mu, 1) / M.subs(mu, 2) - 4) == 0
assert ((1 - k) ** sp.Rational(-3, 2)).subs(k, sp.Rational(1, 2)) > 1     # repulsion raises
assert ((1 + bb) ** sp.Rational(3, 2)).subs(bb, 1) > 1                     # frozen field raises
# CLD: isentropic non-relativistic gas is still n^(5/3): Sackur-Tetrode s depends on n/T^(3/2)
n, T = sp.symbols("n T", positive=True)
ent = sp.Rational(5, 2) - sp.log(n / T ** sp.Rational(3, 2))
Ts = sp.solve(ent - sp.symbols("s"), T)[0]
assert sp.simplify(n * sp.diff(sp.log(n * Ts), n) - sp.Rational(5, 3)) == 0
print("PASS F05: dln M/d lambda=%.3f>0; non-relativistic M=2 M_* at x=%.2f" % (slope / om, x))
