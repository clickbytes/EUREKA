"""R270/F01: one copy. Exact checks of the passivity criterion."""
from fractions import Fraction as Q
from itertools import permutations, product
import sympy as sp


def best_work(E, p):
    """Largest work over all relabellings of the populations."""
    old = sum(e * q for e, q in zip(E, p))
    return max(old - sum(e * q for e, q in zip(E, s)) for s in permutations(p))


def ordered(E, p):
    return all(not (a < b and x < y) for a, x in zip(E, p) for b, y in zip(E, p))


# Swaps give work exactly when populations increase with energy (with degeneracies).
for E in [(0, 1, 2), (0, 0, 1), (0, 1, 1, 3)]:
    for w in product(range(4), repeat=len(E)):
        if sum(w):
            p = [Q(x, sum(w)) for x in w]
            assert (best_work(E, p) == 0) == ordered(E, p), (E, w)

# Abel summation used for sufficiency, with a mixing (not permuting) unitary.
c, s = Q(3, 5), Q(4, 5)
U = sp.Matrix([[c, 0, -s], [0, 1, 0], [s, 0, c]])
V = sp.Matrix([[1, 0, 0], [0, c, -s], [0, s, c]]) * U
assert V * V.T == sp.eye(3)
M = V.multiply_elementwise(V)
E = sp.Matrix([0, 1, 5])
p = sp.Matrix([Q(1, 2), Q(3, 10), Q(1, 5)])
q = M * p
gain = (E.T * q)[0] - (E.T * p)[0]
abel = sum((E[k + 1] - E[k]) * sum(p[i] - q[i] for i in range(k + 1)) for k in range(2))
assert gain == abel and gain >= 0
assert (E.T * V * sp.diag(*p) * V.T).shape == (1, 3)
assert sum(E[i] * (V * sp.diag(*p) * V.T)[i, i] for i in range(3)) == (E.T * q)[0]

# Coherence between different energies gives work to first order.
t, a, b, r, i_ = sp.symbols("t a b r i", real=True)
H = sp.diag(0, 1)
rho = sp.Matrix([[a, r + sp.I * i_], [r - sp.I * i_, b]])
comm = sp.I * (rho * H - H * rho)          # Hermitian
A = -comm
assert sp.expand(A - A.H) == sp.zeros(2, 2)
slope = sp.simplify((sp.I * (H * (A * rho - rho * A))).trace())
assert sp.expand(slope + (comm * comm).trace()) == 0
assert sp.expand(slope + 2 * (r**2 + i_**2)) == 0

# Negative control: an inverted two-level state gives work.
assert best_work((0, 1), (Q(1, 4), Q(3, 4))) == Q(1, 2)
assert best_work((0, 1), (Q(3, 4), Q(1, 4))) == 0
print("PASS F01")
