"""E-021. Exact finite-volume, vacuum, pressure mixture and FLRW controls."""

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


Q = sp.Rational
equal((1+1+2*3)/sp.Integer(4), 2)
equal((1+1+3)/sp.Integer(3), Q(5, 3))
x, t = sp.symbols("x t", real=True)
rho = sp.Function("rho")(x)
average, shift = sp.symbols("average shift")
residual = -rho+average
equal(residual.diff(x), -rho.diff(x))
equal(-shift-(-4*shift)/4, 0)
equal(residual.subs({average: 2, rho: 1}), 1)
equal(residual.subs({average: 2, rho: 3}), -1)
dust, stiff, share = sp.symbols("dust stiff share", nonnegative=True)
trace = -dust+2*stiff
equal(trace.subs({dust: 1-share, stiff: share}), 3*share-1)
equal(trace.subs({dust: 3, stiff: 2}), 1)
equal(trace.subs({dust: 2, stiff: 1}), 0)
equal(trace.subs({dust: 0, stiff: 1}), 2)

A, k, G, c = sp.symbols("A k G c", positive=True)
volume = A**3*(sp.sinh(2*k*t)/(4*k)-t/2)
equal(volume.diff(t), A**3*sp.sinh(k*t)**2)
equal(sp.limit(volume/t**3, t, 0), A**3*k**2/3)
equal(sp.limit(t/volume, t, sp.oo), 0)
# Bound log 2 strictly by tangent-free lower and secant upper integrals.
equal(1/x-sp.S.Half, (2-x)/(2*x))
equal((3-x)/2-1/x, (x-1)*(2-x)/(2*x))
equal(sp.integrate((3-x)/2, (x, 1, 2)), Q(3, 4))
sinh_value = (4-Q(1, 4))/2
assert sinh_value/8-Q(3, 4)/4 > 0
assert sinh_value/8-Q(1, 2)/2 < 0
equal(sp.expand((k*volume).subs({A: sp.S.Half**Q(1, 3), t: sp.log(2)/k})).rewrite(sp.exp),
      Q(15, 64)-sp.log(2)/4)

eta = sp.symbols("eta", real=True)
u = 1-sp.cos(eta)
first = sp.integrate(u, (eta, 0, 2*sp.pi))
fourth = sp.integrate(u**4, (eta, 0, 2*sp.pi))
equal(first, 2*sp.pi)
equal(fourth, 35*sp.pi/4)
equal(sp.limit(u/eta**2, eta, 0), sp.S.Half)
equal(u.subs(eta, 2*sp.pi-eta), u)
rho_star = 3*c**2/(32*sp.pi*G*A**2)
mean = -rho_star*c**2*8*first/fourth
equal(mean, -Q(64, 35)*rho_star*c**2)
equal((8*sp.pi*G/c**4)*mean/4, -12/(35*A**2))
print("PASS F04 spacetime weights, shifts, stiff share, flat grouping and cycloid closure")
