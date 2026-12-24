"""R230/F04: reversal of proper time, causal order, and the sign of -T for a scalar."""
from sympy import Matrix, Rational as R, cos, diag, diff, integrate, pi, simplify, sqrt, symbols

# piecewise inertial worldline, c = 1
segs = [(R(2), R(3, 5)), (R(7), R(-4, 5))]  # (duration, velocity)
tau = lambda s: sum(T * sqrt(1 - v**2) for T, v in s)
rev = [(T, -v) for T, v in reversed(segs)]
assert tau(segs) == tau(rev) > 0
assert tau(segs) == tau(segs[:1]) + tau(segs[1:])

eta = diag(-1, 1, 1, 1)
Th = diag(-1, 1, 1, 1)
dx = Matrix([5, 1, 2, 0])
assert (Th * dx).T * eta * (Th * dx) == dx.T * eta * dx and (dx.T * eta * dx)[0] < 0
assert (Th * dx)[0] == -dx[0]  # precedes <-> follows

t, m, A = symbols("t m A", positive=True)
phi = A * cos(m * t)
# trace of minimal scalar: -(d phi)^2 - 2 m^2 phi^2 with (d phi)^2 = -phidot^2
T = diff(phi, t) ** 2 - 2 * m**2 * phi**2
assert simplify(-T - m**2 * A**2 * (3 * cos(m * t) ** 2 - 1)) == 0
assert simplify((-T).subs(t, pi / (2 * m))) == -(m**2) * A**2
mean = integrate(-T, (t, 0, 2 * pi / m)) / (2 * pi / m)
assert simplify(mean - m**2 * A**2 / 2) == 0
print("PASS F04")
