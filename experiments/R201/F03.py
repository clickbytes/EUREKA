"""Exact branch and normalized phase controls for E-092. Energies in J."""
from sympy import Rational as R, sqrt, symbols, diff, simplify

s = symbols("s", positive=True)
assert simplify(diff(s / sqrt(1+s*s), s) - (1+s*s)**(-R(3, 2))) == 0


def energy_term(q, m, a):
    return sqrt(m*m + q*q) if q <= m*a else (m+a*q)/sqrt(1+a*a)


def beat(momentum_c, upper_contact=R(4, 3), lower_contact=R(3, 4)):
    # M2-M1 = delta = 2, so the constant terms cancel.
    q = abs(momentum_c)
    return (energy_term(q, 4, upper_contact)-energy_term(q, 2, lower_contact))/2


low, mid, high = R(5, 3), R(3), R(55, 12)
assert R(3, 2) < low < mid < high < R(16, 3)
assert [beat(p) for p in (low, -low, high)] == [R(13, 15)]*3
assert beat(mid) == R(4, 5)
# Equal raw phases for three distinct magnitudes, with unequal dwell times.
assert [beat(p)*t for p, t in zip((low, mid, high), (12, 13, 12))] == [R(52, 5)]*3
# The plateau begins at the larger switch, including the switch itself.
assert [beat(p, R(3, 4)) for p in (mid, 4, high)] == [R(4, 5)]*3
assert beat(low, R(3, 4)) > R(4, 5)
print("PASS F03 speed derivative, repeated magnitude, dwell alias, plateau including contact")
