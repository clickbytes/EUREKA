"""F04: exits. Exact checks."""
from itertools import product
from math import prod
from sympy import symbols, sin, cos, diff, simplify, pi, Rational, exp, limit, oo

# sign product is invariant under Psi -> -Psi on any segment
for n in (3, 4):
    for s in product((1, -1), repeat=n):
        for j in range(n):
            t = list(s); t[j] *= -1; t[(j + 1) % n] *= -1
            assert prod(t) == prod(s)
        if prod(s) == -1:
            reach = {tuple(s[i]*f[i]*f[(i + 1) % n] for i in range(n)) for f in product((1, -1), repeat=n)}
            assert (1,)*n not in reach
th, b = symbols('theta beta', positive=True)
U = th**2/(2*b) + cos(th)
assert simplify(diff(U, th) - (th/b - sin(th))) == 0
assert diff(U, th, 2).subs(th, 0) == 1/b - 1          # maximum at 0 for beta>1
# minima at theta* with beta = theta/sin(theta), increasing on (0,pi)
assert simplify(diff(th/sin(th), th) - (sin(th) - th*cos(th))/sin(th)**2) == 0
assert simplify(diff(sin(th) - th*cos(th), th) - th*sin(th)) == 0
assert limit(th/sin(th), th, 0) == 1 and limit(th/sin(th), th, pi, '-') == oo
# half flux is not exact at finite beta
assert diff(U, th).subs(th, pi) == pi/b
# thermal sum over windings (three sectors as an exact witness): smooth in x, not stepped
x = symbols('x')
w = {n: exp(-(n - x)**2) for n in (-1, 0, 1)}
mean = sum((n - x)*v for n, v in w.items())/sum(w.values())
assert simplify(mean.subs(x, 0)) == 0
assert diff(mean, x).subs(x, 0).evalf() < 0 and mean.subs(x, Rational(1, 4)).evalf() != 0
print('F04 PASS')
