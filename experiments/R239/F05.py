"""F05: representation condition, fixed coupling ratio, free U(1) charges, SU(3) factors."""
import itertools
import sympy as sp
from sympy.physics.matrices import msigma
from common import check

T = [msigma(i) / 2 for i in (1, 2, 3)]
f = lambda a, b, c: sp.LeviCivita(a, b, c)
comm = lambda x, y: x * y - y * x


def closes(gens):
    return all((comm(gens[a], gens[b]) - sp.I * sum((f(a, b, c) * gens[c] for c in range(3)), sp.zeros(*gens[0].shape))
                ).applyfunc(sp.simplify) == sp.zeros(*gens[0].shape) for a in range(3) for b in range(3))


c = sp.Symbol("c")
check(closes(T), "doublet closes")
eqs = [e for e in (comm(c * T[0], c * T[1]) - sp.I * c * T[2]) if e != 0]
check(set(sp.solve(eqs[0], c)) == {0, 1}, "coupling ratio is 0 or 1")
check(not closes([2 * t for t in T]), "control: doubled coupling fails")

# the identity delta(D psi) - i lam T D psi = A lam ([T,T] - i f T) psi, on matrix symbols
X = [sp.Matrix(2, 2, sp.symbols(f"x{a}_0:4")) for a in range(3)]
A, lam = sp.symbols("A0:3"), sp.symbols("l0:3")
M = sum((X[a] * A[a] for a in range(3)), sp.zeros(2))
Ml = sum((X[a] * lam[a] for a in range(3)), sp.zeros(2))
fAl = [sum(f(a, b, cc) * A[b] * lam[cc] for b in range(3) for cc in range(3)) for a in range(3)]
# coefficient without derivatives: delta A psi term plus A delta psi term, minus i lam T (-i A T psi)
lhs = -sp.I * sum((X[a] * fAl[a] for a in range(3)), sp.zeros(2)) + M * Ml - Ml * M
rhs = sum((A[a] * lam[b] * (comm(X[a], X[b]) - sp.I * sum((f(cc, a, b) * X[cc] for cc in range(3)), sp.zeros(2)))
           for a in range(3) for b in range(3)), sp.zeros(2))
check((lhs - rhs).expand() == sp.zeros(2), "covariance identity")

# abelian: any real charges commute
q1, q2 = sp.symbols("q1 q2", real=True)
check(comm(sp.diag(q1), sp.diag(q2)) == sp.zeros(1), "charges free")

# SU(3): C_F, C_A from Gell-Mann matrices
r3 = sp.sqrt(3)
I = sp.I
gm = [[[0, 1, 0], [1, 0, 0], [0, 0, 0]], [[0, -I, 0], [I, 0, 0], [0, 0, 0]], [[1, 0, 0], [0, -1, 0], [0, 0, 0]],
      [[0, 0, 1], [0, 0, 0], [1, 0, 0]], [[0, 0, -I], [0, 0, 0], [I, 0, 0]], [[0, 0, 0], [0, 0, 1], [0, 1, 0]],
      [[0, 0, 0], [0, 0, -I], [0, I, 0]], [[1 / r3, 0, 0], [0, 1 / r3, 0], [0, 0, -2 / r3]]]
t = [sp.Matrix(x) / 2 for x in gm]
F3 = {(a, b, cc): sp.simplify(-2 * I * (comm(t[a], t[b]) * t[cc]).trace())
      for a, b, cc in itertools.product(range(8), repeat=3)}
CF = (sum((x * x for x in t), sp.zeros(3))).applyfunc(sp.simplify)
CA = sp.Matrix(8, 8, lambda a, b: sp.simplify(sum(F3[a, x, y] * F3[b, x, y] for x in range(8) for y in range(8))))
check(CF == sp.Rational(4, 3) * sp.eye(3) and CA == 3 * sp.eye(8), "Casimirs")
check(CA[0, 0] / CF[0, 0] == sp.Rational(9, 4), "ratio")
print("PASS F05")
