"""R242/F05: independence versus cell uniformity, and arithmetic on the quoted experiment."""
from itertools import product
from sympy import Rational as R, pi, atan, exp, sqrt, N

# equal weight on a cell of two separately fixed energies factorizes
om1, om2 = 3, 4
cell = list(product(range(om1), range(om2)))
P = {x: R(1, len(cell)) for x in cell}
assert all(P[(i, j)] == sum(P[(i, k)] for k in range(om2)) * sum(P[(k, j)] for k in range(om1))
           for i, j in cell)
# control: one total energy shared by both gives no product for small systems
shell = [(i, j) for i, j in product(range(3), repeat=2) if i + j == 2]
p00 = R(int((0, 0) in shell), len(shell))
pi0 = R(sum(i == 0 for i, _ in shell), len(shell))
pj0 = R(sum(j == 0 for _, j in shell), len(shell))
assert p00 == 0 and pi0 * pj0 == R(1, 9)
# singleton cells make any state cell-uniform, including a correlated one
corr = {(0, 0): R(4, 5), (1, 1): R(1, 5), (0, 1): 0, (1, 0): 0}
assert corr[(1, 1)] != (corr[(1, 0)] + corr[(1, 1)]) * (corr[(0, 1)] + corr[(1, 1)])

# quoted NMR numbers (correlated case): where the reversal of this two-level model ends
hnu = R(41357, 10 ** 4)             # h * 1 kHz in peV
J = R(2151, 10)                     # Hz
def tau(bAinv, bBinv, al):
    pA = 1 / (1 + exp(hnu / bAinv))
    pB = 1 / (1 + exp(hnu / bBinv))
    return N(atan(2 * al / (pA - pB)) / (pi * J) * 1000, 30), N(pA - pB), N(pA), N(pB)

t, dp, pA, pB = tau(R(430, 100), R(366, 100), R(19, 100))
assert 2.19 < t < 2.21 and dp > 0
assert R(19, 100) < N(sqrt(pA * (1 - pA) * pB * (1 - pB))) < R(20, 100)   # 0.20 is no state
def end(d):                                                # populations of Table SI
    return N(atan(2 * R(19, 100) / d) / (pi * J) * 1000, 30)
vals = [end(R(d, 100)) for d in (2, 6)]
assert 2.08 < min(vals) < 2.1 < max(vals) < 2.26
assert abs(t - 2.1) < N(R(232, 100) / 21)                  # within one sampling step
print("PASS F05  tau(ms) =", N(t, 4), N(end(R(4, 100)), 4), N(min(vals), 4), N(max(vals), 4))
