"""Exact momentum-only controls for E-069 with energies in joules."""
from sympy import Matrix, Rational, eye, zeros

ex, ey, ez = eye(3).columnspace()
axes = [ex, ey, ez]
sums = [ex + ey, ex + ez, ey + ez]
plane = [ex, ey, ex + ey, ex - ey, ex + 2*ey, 2*ex + ey]
stress = Matrix([[1, 2, -3], [2, 4, 5], [-3, 5, 6]])
energy = 20
beta = Rational(3, 5)
gamma = Rational(5, 4)


def design(vectors):
    # Unit-direction dyads, avoiding square roots in the six projections.
    return Matrix([[v / (x*x+y*y+z*z) for v in
                    (x*x, y*y, z*z, 2*x*y, 2*x*z, 2*y*z)]
                   for x, y, z in vectors])


def boost(e, s, n, b=beta, g=gamma):
    longitudinal = n.dot(s*n)
    return g*b*(e+longitudinal)*n + b*(s*n-longitudinal*n)


def inverse_column(p, n):
    return (n.dot(p)/(gamma*beta)-energy)*n + (p-n.dot(p)*n)/beta


assert design(plane).rank() == 3
assert design(axes + sums).rank() == 6
for v in plane:
    n = v.normalized()
    assert boost(energy, stress, n) == boost(energy, stress + ez*ez.T, n)

basis = Matrix.hstack(*(v.normalized() for v in sums))
assert basis.det() != 0
columns = []
heights = []
for v in axes + sums:
    n = v.normalized()
    p = boost(energy, stress, n)
    assert p == boost(energy + 1, stress - eye(3), n)
    assert boost(energy, stress, n, 0, 1) == zeros(3, 1)
    heights.append(n.dot(p)/(gamma*beta)-energy)
    if v in sums:
        columns.append(inverse_column(p, n))
assert Matrix.hstack(*columns) * basis.inv() == stress
assert design(axes + sums).inv()*Matrix(heights) == Matrix([1, 4, 6, 2, -3, 5])
print("PASS F02 rank 3 vs 6, scalar and vector inversion, unknown E0 ambiguity, zero speed")
