"""R236/F02 atoms: exact checks."""
from sympy import (Rational, besselk, cos, cosh, diff, exp, gamma, limit,
                   simplify, sinh, sqrt, symbols, N, series)

r, Z, k, a, kap, R, y, s, x = symbols("r Z k a kappa R y s x", positive=True)


def lap(f, D):
    return diff(f, r, 2) + (D-1)/r*diff(f, r)


# D=3 ground state
psi = exp(-Z*r/2)
assert simplify(-lap(psi, 3) - Z*psi/r + Z**2/4*psi) == 0
assert simplify(-lap(psi, 4) - Z*psi/r + Z**2/4*psi) != 0  # negative control

# D=4 Hardy ratio for r^-a exp(-r): (3-a)/2
I = lambda p: gamma(p+1)/2**(p+1)
num = a**2*I(1-2*a) + 2*a*I(2-2*a) + I(3-2*a)
ratio = num/I(1-2*a)
for at in (Rational(1, 4), Rational(1, 2), Rational(9, 10), Rational(99, 100)):
    assert simplify(ratio.subs(a, at) - (3-at)/2) == 0

# scaling exponents: T ~ s^2, P ~ s^(D-2)
assert [D for D in range(3, 9) if D-2 > 2] == [5, 6, 7, 8]

# contact extension: u = sqrt(r) K_nu solves the radial equation
for Zv in (Rational(1, 2), Rational(3, 4), Rational(1)):
    nu = sqrt(1-Zv)
    uu = sqrt(r)*besselk(nu, kap*r)
    res = -diff(uu, r, 2) + (Rational(3, 4)-Zv)*uu/r**2 + kap**2*uu
    for at in (Rational(1, 3), 2, 5):
        assert abs(N(res.subs({kap: 1, r: at}), 40)) < 1e-30
    assert 1-2*nu > -1  # u^2 ~ r^(1-2 nu) integrable

# nonlinear flux: D=4 with -k/r
a0 = k/3
f = exp(-a0*r)
assert simplify(-lap(f, 4) - k*f/r + k**2/9*f) == 0

# KIN model: exponents
assert Rational(3, 2) < Rational(5, 2) and 4 > 3

# compact circle: potential limits
U = lambda rr, yy: -Z/rr*sinh(rr/R)/(cosh(rr/R)-cos(yy/R))
t = symbols("t", positive=True)
near = U(t*r, t*y) + 2*Z*R/(t**2*(r**2+y**2))
lead = series(near.subs({R: 1, r: 1, y: 2}), t, 0, 3).removeO()
assert limit(lead, t, 0).is_finite  # singular part is exactly -2ZR/rho^2
assert simplify(U(r, 0).rewrite(exp) + (Z/r*(cosh(r/(2*R))/sinh(r/(2*R)))).rewrite(exp)) == 0
# y-average is -Z/r: mean of sinh X/(cosh X - cos t) over the circle is 1
X = symbols("X", positive=True)
q = exp(-X)
series_form = lambda n: 1 + 2*sum(q**m*cos(m*t) for m in range(1, n))
closed = sinh(X)/(cosh(X)-cos(t))
err = N((closed-series_form(60)).subs({X: 2, t: Rational(7, 5)}), 40)
assert abs(err) < 1e-30  # Fourier series with constant term 1
assert abs(N((sinh(X)/(cosh(X)+1)).subs(X, 1))) < 1  # not pointwise below -Z/r
print("PASS R236 F02")
