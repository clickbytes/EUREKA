"""F05: SI relations, thermal identity, finite-size aliasing."""
from fractions import Fraction
from sympy import symbols, simplify, exp, cos, pi, Rational, N, sqrt, acosh, log

h = Fraction(662607015, 10**8)/10**34
e = Fraction(1602176634, 10**9)/10**19
RK, KJ = h/e**2, 2*e/h
assert KJ**2*RK == 4/h and KJ*RK == 2/e
assert abs(RK - Fraction(2581280745, 10**5)) < Fraction(1, 10**5)
y = symbols('y')
f = lambda v: 1/(exp(v) + 1)
assert simplify(f(y) + f(-y) - 1) == 0
# thermal identity, k=2 filled levels, finite truncation (terms cancel pairwise)
a, w = symbols('a w')                     # Delta1/kT, hw/kT ; Delta2 = w - a
k, M = 2, 5
lhs = sum(f(-a - j*w) for j in range(k)) + sum(f(w - a + j*w) for j in range(M)) - k
rhs = sum(f(w - a + j*w) for j in range(M)) - sum(f(a + j*w) for j in range(k))
assert simplify(lhs - rhs) == 0
# size: grid average of an analytic periodic function, coshb = 5/4, sinhb = 3/4
q = Rational(1, 2)                        # exp(-b)
exact = Rational(4, 3)                    # continuum average 1/sinh b
err = []
for L in (1, 2, 3, 4, 6):
    if L in (1, 2, 3, 4, 6):
        grid = sum(1/(Rational(5, 4) - cos(2*pi*j/L)) for j in range(L))/L
        assert simplify(grid - exact*(1 + q**L)/(1 - q**L)) == 0
        err.append(simplify(grid - exact))
assert all(err[i] > err[i+1] > 0 for i in range(len(err) - 1))
assert err[0] != 0                        # negative control: one point is not the average
print('F05 PASS')
