"""R397. Measure seconds in 1/kappa for the closed witness."""
from sympy import Rational, cosh, diff, integrate, simplify, sinh, symbols

p, b, kappa = symbols("p b kappa", positive=True)
eta = symbols("eta", real=True)
assert integrate(cosh(eta), (eta, 0, p)) == sinh(p)
assert integrate(sinh(eta), (eta, 0, p)) == cosh(p)-1
assert simplify(integrate(sinh(b*eta), (eta, 0, p)) - (cosh(b*p)-1)/b) == 0


def excursion(root):
    # p=2 log(root), b=1/2, kappa=1, distance=8 light seconds.
    C = (root**2+root**(-2))/2
    S = (root**2-root**(-2))/2
    half_C = (root+1/root)/2
    half_S = (root-1/root)/2
    duration = (8-2*(C-1))/S
    assert duration > 0
    assert 2*(C-1)+duration*S == 8
    return duration, -8*(half_C-1)-2*duration*half_S


out_duration, outgoing = excursion(Rational(2))
back_duration, returning = excursion(Rational(3))
assert out_duration == Rational(46, 15)
assert back_duration == Rational(1, 5)
assert outgoing-returning == -Rational(11, 15)
assert Rational(13, 3) < Rational(64, 9)

# d log f/dv for either exponent. Both rates satisfy the same ODE.
v, V, u = symbols("v V u", real=True)
for sign in (-1, 1):
    slope = -(v+sign*b)/(1-v**2)
    assert simplify(diff(slope, v)+slope**2+(1-b**2)/(1-v**2)**2) == 0
fraction = u/(V+u)
assert simplify(fraction*V-(1-fraction)*u) == 0
at_V, at_u = symbols("at_V at_u")
line_slope = (at_V + at_u)/(V+u)
assert simplify(-at_u+u*line_slope-(fraction*at_V-(1-fraction)*at_u)) == 0
print("PASS R397 ramps, closure, exact difference, curvature and tangent weights")
