"""Exact substitutions for R363, using G=c=1 for the static solution."""
from sympy import Rational, diff, limit, simplify, sqrt, symbols

beta, energy, pressure = symbols("beta energy pressure", positive=True)
lab_energy = (energy + beta**2 * pressure) / (1 - beta**2)
lab_radial = (pressure + beta**2 * energy) / (1 - beta**2)
assert simplify(-lab_energy + lab_radial + energy - pressure) == 0
assert (energy - 3 * pressure).subs(pressure, energy / 3) == 0

x, b = symbols("x b", positive=True)
assert diff(x * b * x**2, x) == 3 * b * x**2
surface = sqrt(1 - b)
local = sqrt(1 - b * x**2)
w = (local - surface) / (3 * surface - local)
gradient = -b * x * (1 + w) * (1 + 3 * w) / (2 * (1 - b * x**2))
assert simplify(w.diff(x) - gradient) == 0
assert w.subs(x, 1) == 0
assert w.diff(x).subs(x, 0) == 0
assert limit(w.subs(x, 0) / b, b, 0) == Rational(1, 4)
assert (3 * surface - 1).subs(b, Rational(8, 9)) == 0

compactness = Rational(1, 2)
gamma = 3
assert gamma * compactness > 1 > compactness
assert (gamma * compactness)**2 - (gamma**2 - 1) * compactness**2 == compactness**2
print("PASS R363 stress trace, uniform sphere, TOV gradient, surface, center, weak limit and boost")
