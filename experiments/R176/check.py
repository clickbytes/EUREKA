"""R176: exact identities for 1D timelike and truncated variable-mass actions."""

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


m, c = sp.symbols("m c", positive=True)
U, acc, G, T, beta = sp.symbols("U a G T beta", real=True)
# G and T are the respective spatial and temporal logarithmic derivatives.
# Use the positive square root throughout the open interval |U| < c.
gamma = 1/sp.sqrt(1-(U/c)**2)


def along(expr):
    return expr.diff(U)*acc + expr.diff(m)*m*(T+U*G)


def acceleration(lagrangian):
    residual = along(lagrangian.diff(U))-lagrangian.diff(m)*m*G
    return sp.cancel(-residual.subs(acc, 0)/residual.diff(acc))


# F01. Canonical energy and momentum.
lag = -m*c**2/gamma
p = lag.diff(U)
energy = U*p-lag
equal(p, m*gamma*U)
equal(energy, m*gamma*c**2)
equal(energy**2-c**2*p**2, m**2*c**4)
equal(energy.subs(U, 0), m*c**2)
equal(p.diff(U), m*gamma**3)

# F02. The prescribed field may exchange both momentum and energy with the probe.
exact = acceleration(lag)
equal(exact, -(1-U**2/c**2)*(c**2*G+U*T))
power = along(energy).subs(acc, exact)
force = along(p).subs(acc, exact)
equal(power, m*c**2*T/gamma)
equal(force, -m*c**2*G/gamma)
equal(power.subs(T, 0), 0)
equal(force.subs(G, 0), 0)

# F03. Expand about beta=0 holding G, T, c fixed. Two velocity derivatives
# lower the first omitted action power by two in the coefficient of acc.
def through(expr, degree):
    return sp.series(expr.subs(U, c*beta), beta, 0, degree+1).removeO()


quadratic = m*(-c**2+U**2/2)
quartic = quadratic+m*U**4/(8*c**2)
equal(through(lag, 5), quartic.subs(U, c*beta))
equal(through(p, 4), quartic.diff(U).subs(U, c*beta))
equal(through(p.diff(U)/m, 3), 1+3*beta**2/2)
low = acceleration(quadratic)
equal(low, -(c**2+U**2/2)*G-U*T)
equal(exact-low, sp.Rational(3, 2)*U**2*G+U**3*T/c**2)
equal(through(acceleration(quartic)-exact, 3), 0)

# F04. Hold event and speed magnitude fixed. Subtract species before reversal.
G2, T2 = sp.symbols("G2 T2", real=True)
forward = exact-exact.subs({G: G2, T: T2})
reverse = forward.subs(U, -U)
factor = 1-U**2/c**2
equal(-(forward+reverse)/(2*c**2*factor), G-G2)
equal(-(forward-reverse)/(2*U*factor), T-T2)  # U != 0
matrix = sp.Matrix([forward, reverse]).jacobian([G, T])
equal(matrix.det(), -2*U*c**2*factor**2)
equal(matrix.subs(U, 0).rank(), 1)
equal(forward.subs({G2: G, T2: T}), 0)

# F05. G=lambda in inverse metres, T=0. Compare coordinate accelerations.
lam = sp.symbols("lambda", real=True)
control = {U: c/10, G: lam, T: 0}
equal(exact.subs(control), -99*c**2*lam/100)
equal(low.subs(control), -201*c**2*lam/200)
equal((exact-low).subs(control), 3*c**2*lam/200)
for law in (exact, low):
    equal(law.subs({G: 0, T: 0}), 0)
    equal(law.subs(U, 0), -c**2*G)
for sign, side in ((1, "-"), (-1, "+")):
    equal(sp.limit(exact, U, sign*c, dir=side), 0)
    if sp.limit(energy, U, sign*c, dir=side) != sp.oo:
        raise AssertionError("expected positive energy divergence")

print("R176 F01–F05: shell, exchange, velocity expansion, reversal and signed witness PASS")
