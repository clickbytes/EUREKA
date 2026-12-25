"""Exact inversion and distinct nonnegative shell populations."""
from fractions import Fraction

import sympy as sp

G, A, b = sp.symbols("G A b")
pressure = (G - A)/3
energy = (G + b**2*pressure)/(1 - b**2)
recovered = ((1 - b**2)*energy + b**2*A/3)/(1 + b**2/3)
assert sp.simplify(recovered - G) == 0
assert pressure.subs({G: 1, A: 1}) == 0
assert sp.diag(3*pressure, 0, 0).trace() == sp.diag(0, 3*pressure, 0).trace()
shells = (1, 2, 3, 6)
for counts in [(2, 0, 10, 0), (0, 10, 0, 2)]:
    assert sum(counts) == 12
    first = sum(Fraction(k*g, 12) for k, g in zip(counts, shells))
    inverse = sum(Fraction(k, 12*g) for k, g in zip(counts, shells))
    assert first == Fraction(8, 3)
    assert inverse == Fraction(4, 9)
    assert (first - inverse)/3 == Fraction(20, 27)
print("R357 isotropic inversion, cold limit, stress and missing tail OK")
