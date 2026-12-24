"""Exact controls for R225/F03: circle, box, half line, Mandelstam-Tamm."""
from sympy import (I, Rational, Matrix, symbols, exp, sqrt, sin, cos, pi, oo,
                   diff, conjugate, integrate, simplify, Abs)

t = symbols('t', real=True)
w = symbols('w', positive=True)


def ip(f, g, a, b):
    return simplify(integrate((conjugate(f) * g).expand(complex=False), (t, a, b)))


def circle(psi):
    """Return norm, both spreads squared, commutator form and predicted form."""
    n = ip(psi, psi, -pi, pi)
    Lp = -I * diff(psi, t)
    mt, ml = ip(psi, t * psi, -pi, pi), ip(psi, Lp, -pi, pi)
    vt = simplify(ip(t * psi, t * psi, -pi, pi) - mt**2)
    vl = simplify(ip(Lp, Lp, -pi, pi) - ml**2)
    form = simplify(ip(t * psi, Lp, -pi, pi) - ip(Lp, t * psi, -pi, pi))
    edge = simplify(psi.subs(t, pi) * conjugate(psi.subs(t, pi)))
    return n, vt, vl, form, simplify(I * (1 - 2 * pi * edge))


n, vt, vl, form, pred = circle(exp(2 * I * t) / sqrt(2 * pi))
assert n == 1 and vl == 0 and vt == pi**2 / 3 and form == 0 == pred
assert vt * vl < Rational(1, 4)          # naive bound fails
# a periodic state that is not an eigenstate: identity still holds, nonzero
p2 = (2 + exp(I * t)) / sqrt(10 * pi)
n, vt, vl, form, pred = circle(p2)
assert n == 1 and simplify(form - pred) == 0 and form != I and form != 0
assert simplify(vt * vl - Abs(form)**2 / 4).evalf() > 0

# box [0,1]: twisted-periodic eigenstate and Dirichlet ground state
one = 1
assert integrate((t - Rational(1, 2))**2, (t, 0, 1)) == Rational(1, 12)
g = sqrt(2) * sin(pi * t)
vx = simplify(integrate((t - Rational(1, 2))**2 * g**2, (t, 0, 1)))
vk = simplify(integrate(diff(g, t)**2, (t, 0, 1)))
assert simplify(vx * vk - (pi**2 / 12 - Rational(1, 2))) == 0
assert (vx * vk).evalf() > Rational(1, 4)

# half line with psi(0) != 0: the right side drops to zero
h = sqrt(2) * exp(-t)
assert integrate(h**2, (t, 0, oo)) == 1
xm = integrate(t * h**2, (t, 0, oo))
assert xm == Rational(1, 2) and 1 - xm * h.subs(t, 0)**2 == 0

# half line: a state strictly below 1/2
h2 = sqrt(2 / sqrt(pi)) * exp(-t**2 / 2)
assert integrate(h2**2, (t, 0, oo)) == 1
m1 = integrate(t * h2**2, (t, 0, oo))
v = simplify(integrate(t**2 * h2**2, (t, 0, oo)) - m1**2)
vd = simplify(integrate(diff(h2, t)**2, (t, 0, oo)))
assert simplify(v * vd - (1 - 2 / pi) / 4) == 0 and (v * vd).evalf() < Rational(1, 4)

# Mandelstam-Tamm, qubit: equality
Om = Matrix([[w / 2, 0], [0, -w / 2]])
X = Matrix([[0, 1], [1, 0]])
psi = Matrix([exp(-I * w * t / 2), exp(I * w * t / 2)]) / sqrt(2)
ev = lambda M: simplify((psi.H * M * psi)[0])
dE2 = simplify(ev(Om * Om) - ev(Om)**2)
dA2 = simplify(1 - ev(X).rewrite(cos)**2)
rate2 = simplify(diff(ev(X).rewrite(cos), t)**2)
assert simplify(dE2 * dA2 - rate2 / 4) == 0 and rate2 != 0
print('PASS R225/F03')
