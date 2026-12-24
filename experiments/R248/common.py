"""Shared symbols and operators for R248 (two space dimensions)."""
from sympy import Function, Matrix, Rational as R, diff, eye, symbols, simplify, expand

t, x, y = symbols("t x y")
X = (x, y)
rho = Function("rho", positive=True)(t, x, y)
T = Function("T", positive=True)(t, x, y)
U = Matrix([Function("ux")(t, x, y), Function("uy")(t, x, y)])
eps = Matrix([[0, 1], [-1, 0]])
I2 = eye(2)


def grad(f):
    return Matrix([diff(f, a) for a in X])


def div(v):
    return sum(diff(v[i], X[i]) for i in range(2))


def divT(M):
    return Matrix([sum(diff(M[i, j], X[j]) for j in range(2)) for i in range(2)])


def gradU(u=U):
    return Matrix(2, 2, lambda i, j: diff(u[i], X[j]))


def contract(A, B):
    return sum(A[i, j] * B[i, j] for i in range(2) for j in range(2))


def zero(e):
    return simplify(expand(e)) == 0
