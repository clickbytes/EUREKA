"""E-003. Exact clock bounds, two moment witnesses and a clipped ramp."""

import sympy as sp

Q = sp.Rational
u, B, mu, m = sp.symbols("u B mu m", positive=True)


def equal(x, y):
    residual = sp.simplify(x-y)
    if residual != 0:
        raise AssertionError(residual)


def h(x):
    return sp.sqrt(1-x**2)


equal(h(u).diff(u, 2), -(1-u**2)**(-Q(3, 2)))
equal(h(u).diff(u, 3), -3*u*(1-u**2)**(-Q(5, 2)))
chord = 1-mu*(1-h(B))/B
equal(chord.subs(mu, 0), 1)
equal(chord.subs(mu, B), h(B))
equal(sp.limit(chord, B, 1, dir="-"), 1-mu)
equal(h(u)**2-(1-u)**2, 2*u*(1-u))
a, b = (B*mu-m)/(B-mu), m/mu
for lo, hi in [(a, B), (0, b)]:
    fraction = (mu-lo)/(hi-lo)
    equal(lo+(hi-lo)*fraction, mu)
    equal(lo**2+(hi**2-lo**2)*fraction, m)
equal(a.subs(m, mu**2), mu)
equal(b.subs(m, mu**2), mu)
equal(a.subs(m, B*mu), 0)
equal(b.subs(m, B*mu), B)


def clock(law):
    equal(sum(x*p for x, p in law), Q(2, 5))
    equal(sum(x*x*p for x, p in law), Q(1, 5))
    equal(sum(p for x, p in law), 1)
    return sum(h(x)*p for x, p in law)


lower = clock([(Q(3, 10), Q(4, 5)), (Q(4, 5), Q(1, 5))])
upper = clock([(0, Q(1, 5)), (Q(1, 2), Q(4, 5))])
M = clock([(Q(1, 5), Q(1, 2)), (Q(3, 5), Q(1, 2))])
N = clock([(0, Q(1, 8)), (Q(2, 5), Q(3, 4)), (Q(4, 5), Q(1, 8))])
equal(M, (2+sp.sqrt(6))/5)
equal(N, (4+3*sp.sqrt(21))/20)
# Strict rational separators certify the radical comparisons by squaring.
for x, n in [(lower, 8832), (N, 8874), (M, 8899), (upper, 8929)]:
    offset, radical = x.as_coeff_Add()
    assert 0 < Q(n-1, 10000)-offset < Q(n, 10000)-offset
    assert (Q(n-1, 10000)-offset)**2 < radical**2 < (Q(n, 10000)-offset)**2

# B=4/5, k=1, shift -1/10. Each flat segment lasts one tenth.
cap = Q(4, 5)
equal(cap/10+sp.integrate(u, (u, 0, cap)), Q(2, 5))
equal((1+h(cap))/10+sp.integrate(h(u), (u, 0, cap)), Q(2, 5)+sp.asin(cap)/2)
equal(chord.subs({mu: Q(2, 5), B: cap}), Q(4, 5))
print("PASS F03 speed bounds, contact moments, equal-moment ambiguity and clipped ramp")
