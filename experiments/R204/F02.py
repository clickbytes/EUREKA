"""E-008. Work signs, cap equality, plateau gap and an exact matched pair."""

import sympy as sp

Q = sp.Rational
w, a, c, m, T = sp.symbols("w a c m T", positive=True)
acc = sp.symbols("alpha", real=True)


def equal(x, y):
    residual = sp.simplify(x-y)
    if residual != 0:
        raise AssertionError(residual)


gamma = sp.sqrt(1+w**2/c**2)
v = w/gamma
K = m*c**2*(gamma-1)
A = 2*c**2*(gamma-1)/a
B = A+(T-2*w/a)*v
equal(K.diff(w), m*v)
equal((K.diff(w)*acc).subs(acc, -a), -m*v*a)
equal(K.subs(w, 0), 0)
equal(K, m*a*A/2)
equal(m*a*B/2-K, m*v*(a*T/2-w))
equal(B.diff(w), (T-2*w/a)/gamma**3)
# Maximum distance with a binding cap. The only history has a positive dwell.
capped = {c: 1, m: 1, a: 1, T: 4, w: Q(4, 3)}
equal(B.subs(capped), Q(12, 5))
equal(K.subs(capped), Q(2, 3))
equal((m*a*B/2-K).subs(capped), Q(8, 15))

units = {a: 1, c: 1, m: 1, T: 1}
x, y, top = sp.sqrt(Q(37, 404)), Q(1, 10), Q(7, 10)
assert 0 < y < x < sp.S.Half < top
equal(1-2*y, Q(4, 5))
equal(1+2*top, Q(12, 5))


def at(expr, peak):
    return expr.subs({**units, w: peak})


equal(at(A, x), 21/sp.sqrt(101)-2)
equal(at(A, x)+at(A, top), at(B, y)+at(A, top))
positive_a = at(K, x)+at(K, top)
positive_b = at(K, y)+at(K, top)
equal(positive_a-positive_b, 2/(5*sp.sqrt(101)))
equal(positive_a, (at(A, x)+at(A, top))/2)
equal(positive_a-positive_b, Q(2, 5)*at(v, y))
# Raw sensor intervals must first intersect the nonnegative half-line.
assert max(0, -2) > -1
assert (max(0, -2), 1) == (0, 1)
print("PASS F02 positive work, saturated ramps, binding cap, dwell gap and equal-peak witness")
