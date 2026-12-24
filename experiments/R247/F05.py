"""R247/F05: exact checks for the parent matrix and the experiment."""
from sympy import Rational as R, apart, integrate, oo, pi, simplify, symbols

k, L, lam, gam, w = symbols("k L lam gamma w", positive=True)
# dichotomous trap position +-L/2, rate lam: force correlation (kL/2)^2 exp(-2 lam |t|)
tau = 1 / (2 * lam)
g = (k * L / 2) ** 2 * tau
J = g / (tau * (gam + k * tau))
wc = k / gam
assert simplify(J - k * L**2 / 2 * lam * wc / (wc + 2 * lam)) == 0
# published inputs of Toyabe et al.: k = 117.5 kT/um^2, L = 0.4608 um, wc = 27.61 /s
E = R("117.5") * R("0.4608") ** 2 / 2
assert abs(float(E) - 12.5) < 0.05
vals = [float(E * n * R("27.61") / (R("27.61") + 2 * n)) for n in (1, 2, 3, 4)]
assert [round(v, 1) for v in vals] == [11.6, 21.8, 30.7, 38.7]
# a slow or absent switch dissipates nothing
assert J.subs(L, 0) == 0
print("predicted heating, kT/s:", [round(v, 1) for v in vals])
print("PASS F05")
