"""F03: erasure below kT ln 2. Each model drops one premise; the kept ones are asserted."""
from sympy import Matrix, zeros, sqrt, eye
from common import *

half = R(1, 2)
# MES dropped: map on the memory alone
bath = bern(R(1, 5))
assert bath == bern(R(1, 5))               # CAN, untouched, so Q = 0 < ln 2

# CAN dropped: bath sharp on the middle level of energies 0, 1, 3/2
E = [0, 1, R(3, 2)]
start = {(0, 1): half, (1, 1): half}
image = {(0, 1): (0, 0), (1, 1): (0, 2)}   # injective, extends to a permutation
assert len(set(image.values())) == 2
end = {image[a]: v for a, v in start.items()}
assert marg(end, 0) == {(0,): 1}           # exact reset
Q = sum(v * E[b] for (m, b), v in end.items()) - 1
assert Q == R(-1, 4)
# CAN dropped, three populated levels (not geometric)
r = [half, R(1, 10), R(2, 5)]
assert r[0] * r[2] != r[1] ** 2
P = {(m, k): half * r[k] for m in (0, 1) for k in range(3)}
P[(0, 2)], P[(1, 1)] = P[(1, 1)], P[(0, 2)]
pm1 = marg(P, 0)[(1,)]
assert pm1 == R(13, 20)
assert sum(v * k for (m, k), v in P.items()) - (r[1] + 2 * r[2]) == R(-3, 20)
assert val(H(bern(pm1)) - ln(2)) < 0       # memory entropy fell

# IND dropped, classical: memory is a copy of a degenerate bath bit, CNOT
P = {(0, 0): half, (1, 1): half}
P1 = {(m ^ b, b): v for (m, b), v in P.items()}
assert marg(P, 1) == {(0,): half, (1,): half}              # CAN, E = 0
assert marg(P1, 0) == {(0,): 1}                            # exact reset, Q = 0

# IND dropped, quantum: memory entangled with degenerate B1; B2 gapped
q = R(1, 3)
x = ln((1 - q) / q)
def ket(i):
    v = zeros(8, 1); v[i] = 1; return v
def idx(m, b1, b2):
    return 4 * m + 2 * b1 + b2
s = 1 / sqrt(2)
bell = [lambda c, a=a, b=b, sg=sg: s * (ket(idx(*a, c)) + sg * ket(idx(*b, c)))
        for a, b, sg in (((0, 0), (1, 1), 1), ((0, 0), (1, 1), -1),
                         ((0, 1), (1, 0), 1), ((0, 1), (1, 0), -1))]
src = [bell[0](0), bell[0](1)] + [f(c) for f in bell[1:] for c in (0, 1)]
first = [idx(0, 0, 0), idx(0, 1, 0)]
dst = [ket(i) for i in first + [i for i in range(8) if i not in first]]
U = zeros(8)
for a, b in zip(src, dst):
    U += b * a.T
assert (U * U.T - eye(8)).applyfunc(lambda z: z.simplify()) == zeros(8)   # MES
rho0 = (1 - q) * src[0] * src[0].T + q * src[1] * src[1].T
rho1 = (U * rho0 * U.T).applyfunc(lambda z: z.simplify())
def ptrace(rho, keep):
    out = zeros(2 ** len(keep))
    for i in range(8):
        for j in range(8):
            a = [(i >> (2 - k)) & 1 for k in range(3)]
            b = [(j >> (2 - k)) & 1 for k in range(3)]
            if all(a[k] == b[k] for k in range(3) if k not in keep):
                r_ = sum(a[k] << (len(keep) - 1 - n) for n, k in enumerate(keep))
                c_ = sum(b[k] << (len(keep) - 1 - n) for n, k in enumerate(keep))
                out[r_, c_] += rho[i, j]
    return out.applyfunc(lambda z: z.simplify())
g2 = Matrix.diag(1 - q, q)
canon = Matrix.diag((1 - q) / 2, q / 2, (1 - q) / 2, q / 2)
assert ptrace(rho0, (1, 2)) == canon                       # CAN
assert ptrace(rho0, (0,)) == eye(2) / 2                    # uniform memory
assert ptrace(rho1, (0,)) == Matrix.diag(1, 0)             # exact reset
end_bath = ptrace(rho1, (1, 2))
assert end_bath == Matrix.diag(1 - q, 0, q, 0)
bQ = x * (0 - q)                                           # B1 has no energy
assert val(bQ) < 0
Dp = D([1 - q, 0, q, 0], [(1 - q) / 2, q / 2, (1 - q) / 2, q / 2])
assert zero(bQ - (-ln(2) + Dp))            # beta Q = S(S|B) + D'

# BPS dropped: inverted bath bit, swap; error 1-b falls as b -> 1
for b in (R(2, 3), R(9, 10), R(999, 1000)):
    x = ln((1 - b) / b)                    # negative: beta < 0
    assert val(x) < 0
    dE = b * 0 + (half - b)                # bath energy change in units E > 0
    assert dE < 0
    bQ = x * dE
    drop = ln(2) - H(bern(b))
    assert val(bQ - drop) >= 0             # the identity: beta Q >= -dS
    # beta < 0 turns this into Q <= -dS/beta < 0: the heat is below kT ln 2 = ln2/beta
    if b > R(3, 4):
        assert val(dE * x - ln(2)) > 0     # beta Q > ln 2 and beta < 0, so Q < ln2/beta

# other conserved quantity: degenerate spins, bath spin with up-probability a
a = R(1, 4)
gamma = ln((1 - a) / a)
dJ = half - a                              # hbar; bath takes the memory's spin
drop = ln(2) - H(bern(a))
assert val(drop) > 0 and val(gamma * dJ - drop) >= 0
assert zero(gamma * dJ - (drop + D(bern(half), bern(a))))  # energy heat is 0

# side information: copy Y of the bit, CNOT, no bath
P = {(0, 0): half, (1, 1): half}
P1 = {(m ^ y, y): v for (m, y), v in P.items()}
assert marg(P1, 0) == {(0,): 1} and marg(P1, 1) == marg(P, 1)
assert zero(H(list(P.values())) - H(list(marg(P, 1).values())))     # S(M|Y)=0
# after review: fixed beta < 0, growing gap; error falls and Q falls without limit
prev_b, prev_Q = R(1, 2), 0
for n in (1, 4, 16, 64):
    b = 1 - R(1, 2 ** n + 1)               # beta E = -n ln 2, beta = -ln 2
    Q = -n * (b - half)
    assert b > prev_b and Q < prev_Q
    prev_b, prev_Q = b, Q
# Werner state, weight 1/2: entangled (partial transpose) but S(M|B) > 0
w = half
psi = Matrix([1, 0, 0, 1]) / sqrt(2)
rho = w * psi * psi.T + (1 - w) * eye(4) / 4
pt = rho.copy()
for i in range(4):
    for j in range(4):
        pt[i, j] = rho[2 * (i // 2) + j % 2, 2 * (j // 2) + i % 2]
assert min(pt.eigenvals()) < 0
assert val(H([R(5, 8), R(1, 8), R(1, 8), R(1, 8)]) - ln(2)) > 0
print("F03 ok")
