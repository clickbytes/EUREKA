"""Exact local detector and two label branches. Momenta in units mc."""
from sympy import Matrix, Rational as R, diag, diff, simplify, symbols, zeros

metric = diag(-1, 1, 1, 1)
boost = Matrix([[R(5, 4), R(3, 4), 0, 0],
                [R(3, 4), R(5, 4), 0, 0],
                [0, 0, 1, 0], [0, 0, 0, 1]])
assert boost.T*metric*boost == metric
H, scale, normalization, length = symbols("H Omega alpha L", positive=True)
x0, x, y, z = symbols("t x y z", real=True)
coordinates = [x0, x, y, z]
states = [H*x0, H*(5*x0-3*x)/4]
directions = []
energies = []


def dot(u, v):
    return (u.T*metric*v)[0]


def response(u, n):
    return -dot(u, n)


for field in states:
    covector = Matrix([diff(field, coordinate) for coordinate in coordinates])
    X = -dot(covector, covector)
    assert X == H**2
    current = X*metric*covector
    assert sum(diff(current[i], coordinates[i]) for i in range(4)) == 0
    n = -metric*covector/H
    assert dot(n, n) == -1
    assert (scale**2*metric)*(X/scale**2) == X*metric
    stress = 4*X*covector*covector.T + X**2*metric
    assert (metric*stress).trace() == 0
    energies.append(stress[0, 0]/H**4)
    directions.append(n)

assert energies == [3, R(21, 4)]
n1, n2 = directions
assert boost*n1 == n2
incoming = [n2, boost.inv()*n1]
assert all(dot(p, p) == -1 for p in incoming)
total = incoming[0]+incoming[1]
assert total == R(5, 2)*n1
U = total*R(2, 5)
assert response(U, n1) == 1
assert response(U, n2) == R(5, 4)
assert response(boost*U, n1) == R(5, 4)
assert response(boost*U, n2) == 1
assert 1-R(10,11)**2 == R(21,121)
for n in directions:
    assert response(boost*U, boost*n) == response(U, n)
    assert simplify((-((scale**2*metric*U/scale).T*n/scale)[0])-response(U, n)) == 0
    assert simplify(dot(normalization*total, n)**2 + response(U, n)**2*dot(normalization*total, normalization*total)) == 0


def out(pair, R_measured):
    return pair if R_measured <= R(11,10) else pair[::-1]


assert out(incoming, R(11, 10)) == incoming
assert out([U, U], 2) == [U, U]
assert incoming[1]-incoming[0] == Matrix([0, -R(3, 2), 0, 0])
assert incoming[0][0] == incoming[1][0]
assert boost*(incoming[1]-incoming[0]) + boost*(incoming[0]-incoming[1]) == zeros(4, 1)
for n in directions:
    outgoing = out(incoming, response(U, n))
    assert outgoing[0]+outgoing[1] == total
    assert [boost*p for p in outgoing] == out([boost*p for p in incoming], response(boost*U, boost*n))

assert dot(Matrix([1, 1, 0, 0]), Matrix([1, 1, 0, 0])) == 0
assert dot(2*incoming[0], 2*incoming[0]) != dot(incoming[1], incoming[1])
print("PASS R402 F01-F05: scalar ratio, local shells, marked swap, transported law, state energies")
