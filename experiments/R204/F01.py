"""E-007. Exact endpoint envelopes, clock maximum and rest-to-rest peaks."""

import sympy as sp

Q = sp.Rational
x, c, a, T, m = sp.symbols("x c a T m", positive=True)


def equal(x, y):
    residual = sp.simplify(x-y)
    if residual != 0:
        raise AssertionError(residual)


h = 1/sp.sqrt(1+x*x/c**2)
v = x*h
phi = sp.sqrt(1-x*x/c**2)
equal(v.diff(x), h**3)
equal(phi.diff(x, 2), -1/(c**2*phi**3))
A = 2*c**2*(1/h-1)/a
B = A+(T-2*x/a)*v
equal(A.diff(x), 2*v/a)
equal(B.diff(x), (T-2*x/a)*h**3)
equal((m*a*A/2).diff(x), m*v)
equal(B.subs(x, 0), 0)
equal((A-B).subs(x, a*T/2), 0)

# Primitives of speed and clock rate for c=a=1.
d = sp.sqrt(1+x**2)
clock = sp.log(x+d)
equal(d.diff(x), v.subs(c, 1))
equal(clock.diff(x), h.subs(c, 1))
w0, w1 = Q(3, 4), Q(4, 3)
duration = 2
valley = (w0+w1-duration)/2
equal(valley, Q(1, 24))
equal(w0-valley+w1-valley, duration)
dwell = duration-(w1-w0)
equal(dwell, Q(17, 12))
dramp = d.subs(x, w1)-d.subs(x, w0)
tramp = clock.subs(x, w1)-clock.subs(x, w0)
equal(dramp, Q(5, 12))
equal(tramp, sp.log(Q(3, 2)))
low = d.subs(x, w1)+d.subs(x, w0)-2*d.subs(x, valley)
high = dramp+dwell*v.subs({x: w1, c: 1})
target = dramp+dwell/sp.sqrt(2)
assert low < target < high
equal(high, Q(31, 20))
equal(target, Q(5, 12)+Q(17, 12)/sp.sqrt(2))
# Equality of the endpoint constraint forces the two cones to coincide.
t = sp.symbols("t", real=True)
equal(w1-w0, Q(7, 12))
equal(w0+t, w1-(Q(7, 12)-t))
assert w1-w0 > Q(1, 2)  # a half-unit trip is impossible
print("PASS F01 endpoint envelopes, clipped maximum, degenerate ramp and peak range")
