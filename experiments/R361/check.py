"""Exact radial Jacobian, angular orthogonality and coarse entropy checks."""
from sympy import exp, Rational, cos, diff, integrate, log, pi, simplify, sin, sqrt, symbols

r, scale, a = symbols("r scale a", positive=True)
# scale = mc, c=1. Use 0<r<1 in the radial change of variable.
q = scale*sqrt(1-r**2)/r
assert simplify(q**2 + scale**2 - (scale/r)**2) == 0
assert simplify(-q**2*diff(q, r) - scale**3*sqrt(1-r**2)/r**4) == 0
assert q.subs(r, 1) == 0

phi = symbols("phi", real=True)
alpha = symbols("alpha", real=True)
weight = 1 + alpha*cos(4*phi)


def average(expr):
    return simplify(integrate(weight*expr, (phi, 0, 2*pi))/(2*pi))


assert average(1) == 1
for harmonic in (1, 2):
    assert average(cos(harmonic*phi)) == 0
    assert average(sin(harmonic*phi)) == 0
assert average(cos(4*phi)) == alpha/2
x = symbols("x", positive=True)
assert diff(x*log(x), x, 2) == 1/x

independent = [Rational(1, 4)]*4
shared = [Rational(1, 2), 0, 0, Rational(1, 2)]


def entropy(probabilities):
    return -sum(p*log(p) for p in probabilities if p)


for law in (independent, shared):
    assert sum(law) == 1
    assert law[0] + law[1] == law[0] + law[2] == Rational(1, 2)
assert simplify(entropy(independent)-entropy(shared)-log(2)) == 0

# Inverse clock x=1/r. D cancels in the logarithmic slope.
assert diff(log(exp(-a*scale*x)), x) == -a*scale
print("PASS R361 F01-F05: radial map, count, angular modes, cell entropy, slope")
