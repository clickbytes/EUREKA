"""R256 F02: count constants by exact linear algebra."""
from sympy import Matrix, symbols, sqrt, zeros, eye, linsolve, linear_eq_to_matrix, diag, simplify, expand

def basis(d):
    out = []
    for i in range(d):
        M = zeros(d, d); M[i, i] = 1; out.append(M)
    pairs = [(1, 2), (0, 2), (0, 1)] if d == 3 else [(0, 1)]
    for i, j in pairs:
        M = zeros(d, d); M[i, j] = M[j, i] = 1 / sqrt(2); out.append(M)
    return out

def rep(f, d):
    B = basis(d)
    return Matrix(len(B), len(B), lambda a, b: sum((B[a].T * f(B[b]))[i, i] for i in range(d)))

def count(gens, d, energy):
    n = d * (d + 1) // 2
    c = symbols(f"c0:{n*n}")
    C = Matrix(n, n, c)
    eqs = []
    for g in gens:
        eqs += list(g * C - C * g)
    if energy:
        eqs += list(C - C.T)
    eqs = [e for e in (expand(q) for q in eqs) if e != 0]
    if not eqs:
        return n * n
    A, _ = linear_eq_to_matrix(eqs, c)
    return n * n - A.rank(simplify=True)

def lie(A):
    return rep(lambda e: A * e - e * A, 3 if A.rows == 3 else 2)

def fin(R):
    return rep(lambda e: R * e * R.T, R.rows)

so3 = [lie(Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]])), lie(Matrix([[0, 0, 0], [0, 0, -1], [0, 1, 0]])),
       lie(Matrix([[0, 0, 1], [0, 0, 0], [-1, 0, 0]]))]
Rz = Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 1]])
Rx = Matrix([[1, 0, 0], [0, 0, -1], [0, 1, 0]])
C3 = Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
O = [fin(Rz), fin(Rx)]
T = [fin(Rz * Rz), fin(C3)]
J = Matrix([[0, -1], [1, 0]])
so2 = [lie(J)]
o2 = so2 + [fin(diag(1, -1))]

assert count([], 3, False) == 36 and count([], 3, True) == 21
assert (count(so3, 3, False), count(so3, 3, True)) == (2, 2)
assert (count(O, 3, False), count(O, 3, True)) == (3, 3)
assert (count(T, 3, False), count(T, 3, True)) == (4, 3)
assert (count(so2, 2, False), count(so2, 2, True)) == (3, 2)
assert (count(o2, 2, False), count(o2, 2, True)) == (2, 2)

# odd modulus: isotropic under rotations, work around a loop
u, v, K, th = symbols("u v K th", real=True)
from sympy import cos, sin, integrate, pi, trigsimp, diff
def odd(e):
    return K * (J * e - e * J)
e = Matrix([[u, v], [v, -u]])
s = odd(e)
assert s.T == s
Q = Matrix([[cos(th), -sin(th)], [sin(th), cos(th)]])
assert (odd(Q * e * Q.T) - Q * s * Q.T).applyfunc(trigsimp) == zeros(2, 2)
loop = e.subs({u: cos(th), v: sin(th)})
work = integrate(trigsimp(sum(odd(loop)[i, j] * diff(loop[i, j], th) for i in range(2) for j in range(2))), (th, 0, 2 * pi))
assert abs(work) == 8 * pi * abs(K) and work != 0

# Cauchy: pair term is fully symmetric; a volume term is not
def E2C(W, E):
    return {(i, j, k, l): diff(W, E[i][j], E[k][l]) for i in range(3) for j in range(3) for k in range(3) for l in range(3)}
E = [[symbols(f"E{i}{j}") for j in range(3)] for i in range(3)]
zero = {E[i][j]: 0 for i in range(3) for j in range(3)}
a2 = symbols("a2")
W = 0
for R in [(1, 2, 0), (1, 1, 3), (2, -1, 1)]:
    r2 = sum(R[i] * (int(i == j) + 2 * E[i][j]) * R[j] for i in range(3) for j in range(3))
    W += a2 * (r2 - sum(x * x for x in R)) ** 2
C = E2C(W, E)
assert C[(0, 0, 1, 1)].subs(zero) == C[(0, 1, 0, 1)].subs(zero)
assert all(expand(C[(i, j, k, l)] - C[(i, k, j, l)]) == 0 for (i, j, k, l) in C)
# negative control: volume term w = B (det(1+2E) - 1)^2
B = symbols("B")
M = Matrix(3, 3, lambda i, j: int(i == j) + E[i][j] + E[j][i])
Cv = E2C(B * (M.det() - 1) ** 2, E)
assert Cv[(0, 0, 1, 1)].subs(zero) == 8 * B and Cv[(0, 1, 0, 1)].subs(zero) == 0
# cubic central-force lattice: Cauchy holds, nu along an axis is not 1/4
import itertools
qa, qb = symbols("qa qb", positive=True)
bonds = [(v, qa if sum(map(abs, v)) == 1 else qb) for v in itertools.product((-1, 0, 1), repeat=3) if sum(map(abs, v)) in (1, 2)]
c11 = sum(w * v[0] ** 4 for v, w in bonds)
c12 = sum(w * v[0] ** 2 * v[1] ** 2 for v, w in bonds)
assert (c11, c12) == (2 * qa + 8 * qb, 4 * qb)
from sympy import Rational
assert (c12 / (c11 + c12)).subs(qa, 8 * qb).cancel() == Rational(1, 7)
assert (c12 / (c11 + c12)).subs(qa, 2 * qb).cancel() == Rational(1, 4)  # the only ratio that gives 1/4

# under pressure the measured moduli break the relation: B12 - B44 = 2p
c, pr, e22, e12 = symbols("c pr e22 e12")
dsig11 = c * e22 - pr * (0 - e22)          # C:e - p(2e - tr e 1), only e22
dsig12 = 2 * c * e12 - pr * 2 * e12        # only e12, C44 = C12 = c
assert expand(dsig11.coeff(e22) - expand(dsig12).coeff(e12) / 2 - 2 * pr) == 0
print("F02 ok")
