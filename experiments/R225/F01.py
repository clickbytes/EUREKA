"""Exact controls for R225/F01."""
from sympy import I, Rational, exp, integrate, oo, pi, simplify, sqrt, symbols, diff, conjugate

x = symbols('x', real=True)
s = symbols('s', positive=True)
b = symbols('b', real=True)


def product(g):
    rho = simplify(g * conjugate(g))
    assert simplify(integrate(rho, (x, -oo, oo)) - 1) == 0
    assert simplify(integrate(x * rho, (x, -oo, oo))) == 0
    d = diff(g, x)
    dx2 = integrate(x**2 * rho, (x, -oo, oo))
    mk = integrate(simplify(-I * conjugate(g) * d), (x, -oo, oo))
    dk2 = integrate(simplify(d * conjugate(d)), (x, -oo, oo)) - mk**2
    return simplify(dx2 * dk2)


norm = (2 * pi)**Rational(-1, 4) / sqrt(s)
assert product(norm * exp(-x**2 / (4 * s**2))) == Rational(1, 4)
# negative control: a chirp is not a minimum state
chirp = product(norm * exp(-(1 + I * b) * x**2 / (4 * s**2)))
assert simplify(chirp - (1 + b**2) / 4) == 0
assert chirp.subs(b, 1) != Rational(1, 4)
# a non-Gaussian state lies strictly above: first Hermite function
h1 = norm * (x / s) * exp(-x**2 / (4 * s**2))
assert product(h1) == Rational(9, 4)
print('PASS R225/F01')
