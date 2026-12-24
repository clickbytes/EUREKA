"""R235 F03: independent systems."""
import itertools
import sympy as sp

R = sp.Rational
r, s, t, p = sp.symbols("r s t p", positive=True)

assert sp.expand_power_base((r * s)**p, force=True) == r**p * s**p
# Normalized power rule factorizes for every integer power of |amp|^2.
A, B = [R(1, 2), R(1, 3), R(1, 6)], [R(3, 4), R(1, 4)]
def rule(v, k):
    n = sum(x**k for x in v)
    return [x**k / n for x in v]
for k in (1, 2, 3, 5):
    joint = rule([a * b for a, b in itertools.product(A, B)], k)
    assert joint == [a * b for a, b in itertools.product(rule(A, k), rule(B, k))]
# A non-multiplicative normalized qubit rule fails to factorize (control).
g = lambda x: 3 * x**2 - 2 * x**3
assert g(R(1, 4))**2 == R(25, 1024) and g(R(1, 16)) == R(23, 2048)
assert 4 * g(R(1, 4)) == R(5, 8)
# r^a normalized on a qubit at r=1/2 forces a=1.
a = sp.symbols("a", real=True)
assert sp.solve(sp.Eq((1 - a) * sp.log(2), 0), a) == [1]
assert R(1, 2)**2 * 2 != 1
# Marginal condition: linear passes, square fails.
assert sp.expand(r * t + r * (1 - t) - r) == 0
assert sp.expand((r * t)**2 + (r * (1 - t))**2 - r**2) != 0
# s^2 is multiplicative but not normalized.
assert sp.expand((r * s)**2 - r**2 * s**2) == 0
# Qubit plus M-outcome normalization forces the offset to vanish.
g0, M_ = sp.symbols("g0 M")
eq = (1 - M_ * g0) * s + g0 + (1 - M_ * g0) * (1 - s) + g0 - 1
assert sp.factor(sp.expand(eq)) == -g0 * (M_ - 2)
print("PASS F03")
