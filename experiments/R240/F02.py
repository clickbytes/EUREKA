"""R240/F02 exact checks: sum of squares, commutator identity, witness, countermodels."""
from itertools import product
import sympy as sp

r2 = sp.sqrt(2)

# Free algebra: {word: coefficient}.
def add(*ts):
    out = {}
    for c, t in ts:
        for w, v in t.items():
            out[w] = sp.expand(out.get(w, 0) + c * v)
    return {w: v for w, v in out.items() if v != 0}

def mul(p, q):
    out = {}
    for (w1, v1), (w2, v2) in product(p.items(), q.items()):
        out = add((1, out), (1, {w1 + w2: v1 * v2}))
    return out

A0, A1, B0, B1 = ({(n,): 1} for n in ('A0', 'A1', 'B0', 'B1'))
anti = lambda x, y: add((sp.Rational(1, 2), mul(x, y)), (sp.Rational(1, 2), mul(y, x)))
Bp, Bm = add((1, B0), (1, B1)), add((1, B0), (-1, B1))
S = add((1, anti(A0, Bp)), (1, anti(A1, Bm)))
u, v = add((1, A0), (-1 / r2, Bp)), add((1, A1), (-1 / r2, Bm))
lhs = add((1 / r2, mul(u, u)), (1 / r2, mul(v, v)))
sq = add(*[(1 / r2, mul(x, x)) for x in (A0, A1, B0, B1)])
assert add((1, lhs), (-1, sq), (1, S)) == {}          # no commutation used
# Negative control: with a wrong constant the identity fails.
assert add((1, lhs), (-1, add((1 / sp.Integer(2), sq))), (1, S)) != {}

def reduce(p):
    """Alice commutes with Bob; A^2 = B^2 = 1."""
    out = {}
    for w, c in p.items():
        word = []
        for letter in sorted(w, key=lambda s: s[0]):
            if word and word[-1] == letter:
                word.pop()
            else:
                word.append(letter)
        out = add((1, out), (1, {tuple(word): c}))
    return out

S2 = reduce(mul(S, S))
comm = lambda x, y: add((1, mul(x, y)), (-1, mul(y, x)))
assert add((1, S2), (-1, {(): 4}), (1, reduce(mul(comm(A0, A1), comm(B0, B1))))) == {}
assert add((1, S2), (-1, {(): 4})) != {}

I, Z, X = sp.eye(2), sp.diag(1, -1), sp.Matrix([[0, 1], [1, 0]])
kron = sp.kronecker_product
tr = lambda M: sp.simplify(M.trace())
phi = sp.Matrix([1, 0, 0, 1]) / r2
rho = phi * phi.T
A, B = [Z, X], [(Z + X) / r2, (Z - X) / r2]
E = lambda st, A, B: {(x, y): tr(st * kron(A[x], B[y])) for x, y in product((0, 1), repeat=2)}
chsh = lambda E: sp.simplify(E[0, 0] + E[0, 1] + E[1, 0] - E[1, 1])
assert all(M * M == I or sp.simplify(M * M - I) == sp.zeros(2) for M in A + B)
assert chsh(E(rho, A, B)) == 2 * r2
assert chsh(E(rho, A, [2 * M for M in B])) == 4 * r2 and chsh(E(rho, [2 * M for M in A], [2 * M for M in B])) == 8 * r2

# Non-positive W with product measurements.
W = (sp.eye(4) + kron(Z, Z) + kron(Z, X) + kron(X, Z) - kron(X, X)) / 4
assert W == W.T and W.trace() == 1
assert min(W.eigenvals(), key=lambda e: float(e)) < 0
assert chsh(E(W, [Z, X], [Z, X])) == 4
for x, y, a, b in product((0, 1), (0, 1), (1, -1), (1, -1)):
    M = [Z, X]
    p = tr(W * kron((I + a * M[x]) / 2, (I + b * M[y]) / 2))
    assert p == sp.Rational(1 + a * b * (-1) ** (x * y), 4)

# Symmetrized "probability" without commutation can be negative.
EZ, EX = (I + Z) / 2, (I + X) / 2
st = (I - (X + Z) / r2) / 2
assert min(st.eigenvals(), key=lambda e: float(e)) == 0
val = tr(st * (EZ * EX + EX * EZ) / 2)
assert sp.simplify(val - (1 - r2) / 4) == 0 and val < 0
# Sequential projective measurement gives the symmetrized correlator.
a, b, c, d, e, f = sp.symbols('a b c d e f')
Bg = sp.Matrix([[d, e - sp.I * f], [e + sp.I * f, a]])
for Ag in (Z, X, (Z + X) / r2):
    Pp, Pm = (I + Ag) / 2, (I - Ag) / 2
    assert sp.simplify(Pp * Bg * Pp - Pm * Bg * Pm - (Ag * Bg + Bg * Ag) / 2) == sp.zeros(2)
# Commuting settings on one side: no violation.
assert abs(float(chsh(E(rho, [Z, Z], B)))) <= 2
print('PASS R240/F02')
