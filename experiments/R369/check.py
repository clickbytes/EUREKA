"""R369 exact local algebra. Ray and boost examples lie in a time-space plane."""
from sympy import Matrix, Rational, diag, eye, limit, simplify, sqrt, symbols


def contraction(g, u, v):
    return (u.T * g * v)[0]


def response(g, velocity, direction, coupling):
    speed_squared = 1 - (
        contraction(g, velocity, velocity) * contraction(g, direction, direction)
        / contraction(g, velocity, direction)**2
    )
    return 1 + coupling * speed_squared


metric = diag(-1, 1)
n = Matrix([1, 0])
a, beta = symbols("a beta", real=True)
# Real branch for |beta|<1. The plus sign is an active boost.
boost = Matrix([[1, beta], [beta, 1]]) / sqrt(1 - beta**2)
u = boost * n
assert simplify(boost.T * metric * boost - metric) == Matrix.zeros(2)
assert simplify(boost * boost.subs(beta, -beta)) == eye(2)

# A shear tests passive covariance beyond changes of orthonormal basis.
jacobian = Matrix([[2, 1], [1, 3]])
rewritten_metric = jacobian.inv().T * metric * jacobian.inv()
expected = response(metric, u, n, a)
assert simplify(response(rewritten_metric, jacobian * u, jacobian * n, a) - expected) == 0
omega, scale_u, scale_n, reference = symbols("omega scale_u scale_n reference", positive=True)
scaled = response(omega**2 * metric, scale_u * u, scale_n * n, a)
assert simplify(scaled - expected) == 0
assert simplify((expected / reference) / (1 / reference) - expected) == 0

# Moving both rays preserves the reading. Moving one ray can change it.
common = response(metric, boost * u, boost * n, a)
assert simplify(common - expected) == 0
assert simplify(expected - 1 - a * beta**2) == 0
assert simplify(expected.subs(beta, -beta) - expected) == 0
assert expected.subs(a, 0) == expected.subs(beta, 0) == 1
assert limit(expected, beta, 1, dir="-") == 1 + a
assert expected.subs({a: Rational(1, 2), beta: Rational(3, 5)}) == Rational(59, 50)
# The FR02 finite-speed coordinate map uses the inverse boost in (ct,x).
c, v = symbols("c v", positive=True)
K = 1 / c**2
fr02 = Matrix([[1, -K * v], [-v, 1]]) / sqrt(1 - K * v**2)
assert simplify(diag(c, 1) * fr02 * diag(1/c, 1) - boost.subs(beta, -v/c)) == Matrix.zeros(2)
print("PASS R369 passive shear and units, common boost, differential clocks, FR02 map")
