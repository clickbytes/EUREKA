"""R248/F02: count first-order constitutive coefficients by exact linear algebra."""
from sympy import Matrix, Rational as R, eye, zeros, diag
from common import *

E = lambda i, j: Matrix(3, 3, lambda a, b: 1 if (a, b) == (i, j) else 0)


def rots(d):
    """Infinitesimal generators of SO(d)."""
    out = []
    for i in range(d):
        for j in range(i + 1, d):
            out.append(Matrix(d, d, lambda a, b: int((a, b) == (i, j)) - int((a, b) == (j, i))))
    return out


def mirror(d, k):
    return Matrix(d, d, lambda a, b: (-1 if a == k else 1) if a == b else 0)


def basis(kind, d):
    n = lambda f: Matrix(d, d, f)
    unit = lambda i, j: n(lambda a, b: int((a, b) == (i, j)))
    if kind == "tensor":
        return [unit(i, j) for i in range(d) for j in range(d)]
    if kind == "sym":
        return [unit(i, j) + (unit(j, i) if i != j else zeros(d)) for i in range(d) for j in range(i, d)]
    return [Matrix(d, 1, lambda a, b: int(a == i)) for i in range(d)]  # vector


def coords(M, B):
    A = Matrix.hstack(*[b.reshape(len(b), 1) for b in B])
    sol, params = A.gauss_jordan_solve(M.reshape(len(M), 1))
    assert not params
    return sol


def action(kind, d, g, infinitesimal):
    B = basis(kind, d)

    def act(M):
        if kind == "vector":
            return g * M
        return g * M + M * g.T if infinitesimal else g * M * g.T

    return Matrix.hstack(*[coords(act(b), B) for b in B])


def count(inputs, output, d, gens, mirrors):
    """Dimension of linear maps from a sum of input reps to the output rep, equivariant."""
    total = 0
    for kind in inputs:  # the condition is linear and splits over the inputs
        n, m = len(basis(kind, d)), len(basis(output, d))
        rows = []
        ops = [(action(kind, d, g, True), action(output, d, g, True)) for g in gens]
        ops += [(action(kind, d, g, False), action(output, d, g, False)) for g in mirrors]
        for A, B in ops:
            cols = []
            for k in range(m * n):
                L = Matrix(m, n, lambda i, j: int(i * n + j == k))
                cols.append((L * A - B * L).reshape(m * n, 1))
            rows.append(Matrix.hstack(*cols))
        total += m * n - (Matrix.vstack(*rows).rank() if rows else 0)
    return total


# two dimensions
r2, m2 = rots(2), [mirror(2, 0)]
assert count(["tensor"], "sym", 2, r2, m2) == 2  # eta, zeta
assert count(["tensor"], "sym", 2, r2, []) == 4  # plus odd viscosity and trace from vorticity
assert count(["tensor"], "tensor", 2, r2, m2) == 3
assert count(["tensor"], "tensor", 2, r2, []) == 6
assert count(["vector", "vector"], "vector", 2, r2, m2) == 2  # grad rho, grad T
assert count(["vector", "vector"], "vector", 2, r2, []) == 4
# three dimensions, isotropic
r3, m3 = rots(3), [mirror(3, 0)]
assert count(["tensor"], "sym", 3, r3, m3) == 2
assert count(["tensor"], "sym", 3, r3, []) == 2
assert count(["tensor"], "tensor", 3, r3, m3) == 3
assert count(["vector", "vector"], "vector", 3, r3, m3) == 2
assert count(["vector", "vector"], "vector", 3, r3, []) == 2
assert count(["tensor"], "vector", 3, r3, []) == 1  # vorticity into heat flux
assert count(["tensor"], "vector", 3, r3, m3) == 0
assert count(["vector", "vector"], "sym", 3, r3, []) == 0
# one distinguished axis z
rz = [Matrix([[0, 1, 0], [-1, 0, 0], [0, 0, 0]])]
vert, horiz = mirror(3, 0), mirror(3, 2)
assert count(["tensor"], "sym", 3, rz, []) == 12
assert count(["tensor"], "sym", 3, rz, [horiz]) == 12  # axial vector such as a magnetic field
assert count(["tensor"], "sym", 3, rz, [vert, horiz]) == 7
assert count(["sym"], "sym", 3, rz, [horiz]) == 8  # stress from strain rate only
assert count(["sym"], "sym", 3, rz, [vert, horiz]) == 6
assert count(["vector", "vector"], "sym", 3, rz, []) == 8  # axis with an arrow: gradients enter the stress
assert count(["vector", "vector"], "sym", 3, rz, [horiz]) == 0
assert count(["vector", "vector"], "vector", 3, rz, [horiz]) == 6
assert count(["tensor"], "sym", 3, [], []) == 54  # control: no symmetry
# only rotations about z: angular momentum gives only Pi_xy = Pi_yx
_base = basis


def basis(kind, d):
    if kind != "lz":
        return _base(kind, d)
    n = lambda i, j: Matrix(3, 3, lambda a, b: int((a, b) == (i, j)))
    return [n(0, 0), n(1, 1), n(2, 2), n(0, 1) + n(1, 0), n(0, 2), n(2, 0), n(1, 2), n(2, 1)]


assert count(["tensor"], "lz", 3, rz, [horiz]) == 16
assert count(["tensor"], "lz", 3, rz, [vert, horiz]) == 9
assert count(["sym"], "lz", 3, rz, [horiz]) == 10
assert count(["sym"], "lz", 3, rz, [vert, horiz]) == 7
assert count(["vector", "vector"], "lz", 3, rz, []) == 12
print("PASS F02")
