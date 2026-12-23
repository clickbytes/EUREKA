"""R201/F05. Exact checks for jump witnesses and continuous limits."""

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


def require(condition):
    if not condition:
        raise AssertionError("failed exact comparison")


# E-152. The reciprocal residual vanishes only at the two indicated contacts.
z, e, t = sp.symbols("z e t", positive=True)
poly = (z**2-(e+2*t)*z+2*e*t+t**2)/(e*t**2)
equal(1/z-poly, (e-z)*(z-t)**2/(e*t**2*z))
a, b, mu, variance = map(sp.Rational, ["1/4", "1", "5/8", "1/16"])
u, v = mu+variance/(mu-a), mu-variance/(b-mu)
nodes = (a, v, u, b)
require(a < v < mu < u < b)
D = sp.Matrix([[x**k for x in nodes] for k in (0, 1, 2, -1)])
require(D.det() != 0)


def moments(H):
    return sp.Matrix([1, mu, mu**2+variance, H])


lower = sp.Matrix([4, 0, 9, 0])/13
upper = sp.Matrix([0, 9, 0, 4])/13
H1, H2 = sp.Rational(40, 19), sp.Rational(20, 11)
require(D*lower == moments(H1) and D*upper == moments(H2))
equal(1/H1, sp.Rational(19, 40))
equal(1/H2, sp.Rational(11, 20))

# Three equal-time ramps. Linear z^2 means normalized density 2z/(h^2-l^2).
parts = []
for low, high in zip(nodes, nodes[1:]):
    parts.append(sp.Matrix([sp.integrate(2*z*z**k, (z, low, high))/(high**2-low**2)
                            for k in (0, 1, 2, -1)]))
mean_ramp = sum(parts, sp.zeros(4, 1))/3
w = (lower+upper)/2
correction = D.inv()*mean_ramp
delta = min(wi/(2*ci) for wi, ci in zip(w, correction) if ci > 0)
waits = w-delta*correction
require(0 < delta < 1 and all(wi > 0 for wi in waits))
equal(sum(waits)+delta, 1)
require(D*waits+delta*mean_ramp == moments((H1+H2)/2))

# E-153. Sharp centered ramp from the low to the high pair.
lo, hi, M = sp.symbols("lo hi M", positive=True)
equal((sp.sqrt(hi)-sp.sqrt(lo))/(sp.sqrt(hi)+sp.sqrt(lo))
      -(hi-M)*(M-lo)/(M*(hi-lo)), (M-sp.sqrt(hi*lo))**2/(M*(hi-lo)))
s, d = sp.symbols("s d", real=True)
x, multiplier = sp.S.Half+s, 1+3*s


def average(f):
    return ((sp.Rational(2, 3)-d/2)*f.subs(s, 0)
            +(sp.Rational(1, 3)-d/2)*f.subs(s, 1)
            +d*sp.integrate(f, (s, 0, 1)))


equal(average(multiplier), 2)
equal(average(x), sp.Rational(5, 6))
for state, sign in ((x, 1), (2-x, -1)):
    shift = average(multiplier*state)/average(multiplier)-average(state)
    equal(shift, sign*(sp.Rational(1, 3)-d/4))
    equal(shift.subs(d, 0), sp.Rational(sign, 3))
print("R201 F05: duration contacts, continuous moment correction and bias limits PASS")
