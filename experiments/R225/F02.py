"""Exact controls for R225/F02: Madelung identity, dust countermodel, mixtures."""
from sympy import (I, Rational, Function, symbols, exp, sqrt, diff, conjugate,
                   simplify, expand, integrate, oo, pi)

x = symbols('x', real=True)
lam, s = symbols('lam s', positive=True)
r = Function('r', real=True)(x)   # r = sqrt(rho)
S = Function('S', real=True)(x)
psi = r * exp(I * S / lam)
d = diff(psi, x)
rv, rp, Sp = symbols('rv rp Sp', real=True)
model = (rp + I * rv * Sp / lam) * exp(I * S / lam)
assert simplify(d - model.subs({rv: r, rp: diff(r, x), Sp: diff(S, x)})) == 0
A = rp + I * rv * Sp / lam
assert expand(lam**2 * A * conjugate(A) - (rv**2 * Sp**2 + lam**2 * rp**2)) == 0
# Chirped Gaussian dust S = q x^2/2: wave spread = particle term + shape term
q = symbols('q', real=True)
r0 = (2 * pi)**Rational(-1, 4) / sqrt(s) * exp(-x**2 / (4 * s**2))


def dust(phase):
    w = r0 * exp(I * phase / lam)
    dw = diff(w, x)
    total = lam**2 * integrate(simplify(dw * conjugate(dw)), (x, -oo, oo))
    mean_wave = lam * integrate(simplify(-I * conjugate(w) * dw), (x, -oo, oo))
    mean = integrate(diff(phase, x) * r0**2, (x, -oo, oo))
    particle = integrate((diff(phase, x) - mean)**2 * r0**2, (x, -oo, oo))
    return (simplify(total - mean_wave**2), simplify(particle))


shape = lam**2 * integrate(diff(r0, x)**2, (x, -oo, oo))
dx2 = integrate(x**2 * r0**2, (x, -oo, oo))
for phase in (q * x**2 / 2, 3 * x):
    wave, particle = dust(phase)
    assert simplify(wave - particle - shape) == 0
# S = const: the wave saturates the bound and the particles have no spread
wave, particle = dust(0 * x)
assert simplify(dx2 * wave - lam**2 / 4) == 0
assert simplify(dx2 * particle - lam**2 / 4) != 0 and particle == 0

# mixture lemma: the Cauchy-Schwarz gap is a square
w, a1, a2, b1, b2 = symbols('w a1 a2 b1 b2', positive=True)
gap = ((w * a1**2 + (1 - w) * a2**2) * (w * b1**2 + (1 - w) * b2**2)
       - (w * a1 * b1 + (1 - w) * a2 * b2)**2)
assert expand(gap - w * (1 - w) * (a1 * b2 - a2 * b1)**2) == 0

# M0 dropped: two different Gaussians serve position and momentum
e = symbols('e', positive=True)
prod2 = dx2.subs(s, e) * (shape / lam**2).subs(s, 1 / e)
assert simplify(prod2 - e**4 / 4) == 0 and prod2.subs(e, Rational(1, 10)) < Rational(1, 4)
print('PASS R225/F02')
