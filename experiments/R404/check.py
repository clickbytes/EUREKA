"""Exact controls for two local independently specified trial scalar solutions."""
import sympy as sp

A, B, L, rho, omega, q = sp.symbols("A B L rho omega q", positive=True)
t, x, eta, old, lam = sp.symbols("t x eta old lam", real=True)
phi = A*t
psi = B*(t*sp.cosh(eta)-x*sp.sinh(eta))


def norm(field):
    return sp.simplify(sp.diff(field, t)**2-sp.diff(field, x)**2)


def divergence(field):
    strength = norm(field)
    return sp.simplify(-sp.diff(strength*sp.diff(field, t), t)
                       + sp.diff(strength*sp.diff(field, x), x))


for trial in (phi, psi, q*phi+old):
    assert divergence(trial) == 0
assert norm(phi) == A**2
assert norm(psi) == B**2
assert norm(q*phi+old) == q**2*A**2
assert sp.simplify(sp.diff(psi, t)/sp.diff(phi, t) - B*sp.cosh(eta)/A) == 0
assert sp.simplify(sp.cosh(sp.log(2)).rewrite(sp.exp)) == sp.Rational(5, 4)
assert sp.simplify(sp.tanh(sp.log(2)).rewrite(sp.exp)) == sp.Rational(3, 5)
F = sp.Function("F")
assert sp.simplify(divergence(F(A*t)) + 3*sp.diff(F(A*t), t)**2*sp.diff(F(A*t), t, 2)) == 0
radial = sp.Rational(3, 2)*B*rho**sp.Rational(2, 3)
rate = sp.diff(radial, rho)
assert sp.simplify(rho*rate**3) == B**3
assert sp.diff(-rho*rate**3, rho).simplify() == 0
matched = rate.subs(B, A*L**sp.Rational(1, 3))
assert matched.subs(rho, L) == A
assert matched.subs(rho, 8*L) == A/2
assert sp.integrate(matched, (rho, L, 8*L))/(7*A*L) == sp.Rational(9, 14)
blend = lam*A**2 + (1-lam)*matched**2
assert sp.simplify(blend.subs(rho, 8*L)/A**2-(1+3*lam)/4) == 0
assert sp.simplify((1/omega**2)*blend*omega**2-blend) == 0
assert sp.simplify(blend.subs(rho, L)-A**2) == 0
assert sp.simplify(blend.subs({rho: 8*L, lam: sp.Rational(1, 2)})/A**2) == sp.Rational(5, 8)
print("R404 affine and radial fields, aligned data, tilt, calibrated counts and mixed scales PASS")
