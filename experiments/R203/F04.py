"""E-004. Exact synchronization, work, transfer and two-cell controls."""
import sympy as s

D, c, U, Q = s.symbols("D c U Q", positive=True)
eps, v, p = s.symbols("epsilon v p", real=True)
T = 2*D/c
legs = [D*(1+i*eps)/c for i in (1, -1)]
assert s.expand(sum(legs) - T) == 0
for dt, dx in zip(legs, (D, -D)):
    assert s.expand((c*dt - eps*dx)**2 - dx**2) == 0
assert [s.cancel(t/T).subs(eps, s.Rational(1, 2)) for t in legs] == [s.Rational(3, 4), s.Rational(1, 4)]
assert legs[0].subs(eps, -1) == legs[1].subs(eps, 1) == 0

gamma = 1/s.sqrt(1-v**2/c**2)
assert s.simplify(c**2*gamma.diff(v) - v*gamma**3) == 0
for emitted, stored, kinetic in [(0, 0, 10), (2, 0, 8), (2, -1, 9), (2, -2, 10), (0, -1, 11)]:
    assert emitted >= 0 and kinetic >= 0 and kinetic + emitted + stored == 10

E = s.sqrt(U**2+(p*c)**2)
assert E.diff(p) == p*c**2/E and E.diff(U) == U/E
after = E.subs(U, U+Q)
assert s.expand((after-E)*(after+E) - Q*(2*U+Q)) == 0
assert s.expand((E+Q)**2 - after**2 - 2*Q*(E-U)) == 0
assert s.simplify(gamma**2*Q**2 - (gamma*v*Q/c)**2 - Q**2) == 0
assert (after-E).subs(p, 0) == (gamma*Q).subs(v, 0) == Q
# Lab energy and c times momentum in joules. Opposed null packets.
for right, left, expected_q in [
        ((s.sqrt(34)-5)/2, (s.sqrt(34)-5)/2, 1),
        (s.Integer(1), s.Rational(1, 4), 1),
        (s.Rational(5, 8), s.Rational(5, 8), s.sqrt(481)/4-4)]:
    assert right > 0 and left > 0
    assert s.expand((5+right+left)**2 - (3+right-left)**2 - (4+expected_q)**2) == 0
assert 0 < s.sqrt(34)-5 < 1 < s.Rational(5, 4)
assert s.sqrt(481)/4-4 > 1

F, area = s.symbols("F area", positive=True)
# x on the heavier side interpolates between equal and single-cell loading.
t = s.symbols("t", nonnegative=True)
x = F*(1+t)/2
assert s.expand(2*x/area - (1+t)*F/area) == 0
assert s.expand(x - (F-x)) == F*t
assert x.subs(t, 1) == F and x.subs(F, 0) == 0
alpha = s.symbols("alpha", positive=True)
assert s.limit(F/(alpha*area), alpha, 0, dir="+") == s.oo
print("PASS F04 null legs, field ledger, receiver protocol and calibration, equal-cell pressure limits")
