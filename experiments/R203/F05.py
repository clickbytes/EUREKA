"""E-006. Rest endpoints, proper acceleration and exact clock extremizers."""

import sympy as sp

Q = sp.Rational
c, a, T, D, p = sp.symbols("c a T D p", positive=True)
eta = sp.symbols("eta", real=True)


def equal(x, y):
    residual = sp.simplify(x-y)
    if residual != 0:
        raise AssertionError(residual)


gamma = sp.sqrt(1+p**2/c**2)
h = 1/gamma
v = p*h
A = 2*c**2*(gamma-1)/a
H = 2*c*sp.asinh(p/c)/a
L = A+(T-2*p/a)*v
r = p/(c**2*(1+gamma))
q = (D-A)/v
rest = T-2*p/a-q
clock = H+q*h+rest
equal((c*sp.sinh(eta)).diff(eta)/sp.cosh(eta), c)
equal(v.diff(p), h**3)
equal(A.diff(p), 2*v/a)
equal(H.diff(p), 2*h/a)
equal(L.diff(p), (T-2*p/a)*h**3)
equal(L.diff(p).subs(p, a*T/2), 0)
equal(r*v, 1-h)
equal(r.diff(p), 1/(c**2*gamma*(1+gamma)))
equal(-clock.diff(p), r.diff(p)*(D-A))
equal(A+q*v, D)
equal(rest, (L-D)/v)
equal(clock.subs(D, L), H+(T-2*p/a)*h)
equal(clock.subs(D, A), H+T-2*p/a)
equal(L.subs(p, 0), 0)
equal((H+(T-2*p/a)*h).subs(p, 0), T)

# Violation if the derivative cap is imposed without absolute continuity.
triangle = L.subs({c: 1, a: 1, T: 1, p: Q(1, 2)})
equal(triangle, sp.sqrt(5)-2)
assert triangle < Q(1, 4) < 1/(2*sp.sqrt(2))

# Two distinct extrema for a capped trip. asinh(x)=log(x+sqrt(1+x^2)).
W, P = Q(3, 4), Q(4, 3)
controls = {c: 1, a: 1, T: 4, D: 2}
for peak, dwell, idle, crossing in [(W, Q(5, 2), 0, 2), (P, Q(5, 6), Q(1, 2), 3)]:
    at = {**controls, p: peak}
    equal(q.subs(at), dwell)
    equal(rest.subs(at), idle)
    equal((p/c+gamma).subs(at), crossing)
    equal(clock.subs(at)-H.subs(at), 2 if peak == W else 1)
equal(L.subs({**controls, p: W}), 2)
equal(L.subs({**controls, p: P}), Q(12, 5))
equal(rest.subs({**controls, D: Q(12, 5), p: P}), 0)
print("PASS F05 signed acceleration, pulse extrema, reachability and singular-ramp obstruction")
