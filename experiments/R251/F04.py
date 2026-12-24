"""R251 F04: floor on the ground-state weight from a finite bath."""
from itertools import permutations
from math import comb
from sympy import Matrix, Rational as R, kronecker_product, diag, sqrt

lam = R(1, 3)
rho = diag(1 - lam, lam)
boltz = [R(4), R(2), R(1)]                      # bath weights, e^{-beta E}
ZB = sum(boltz)
gam = diag(*[b / ZB for b in boltz])
tau = kronecker_product(rho, gam)
evs = [tau[i, i] for i in range(6)]
floor = sum(sorted(evs)[:3])
# Delta: e^{-beta Delta_B} = 1/4
assert floor >= (2 - 1) * lam * R(1, 4) > 0
assert min(sum(p[3:]) for p in permutations(evs)) == floor


def rot(n, i, j):
    U = Matrix.eye(n)
    U[i, i] = U[j, j] = R(3, 5)
    U[i, j], U[j, i] = R(-4, 5), R(4, 5)
    return U


U = rot(6, 0, 3) * rot(6, 1, 4) * rot(6, 2, 3) * rot(6, 0, 5)
out = U * tau * U.T
w = sum(out[i, i] for i in range(3, 6))
assert w >= floor
assert min(out[0, 0] + out[1, 1] + out[2, 2], w) >= lam * R(1, 4)

# IND dropped: thermofield state, marginals thermal, rotate to |00>
p = R(1, 3)
psi = Matrix([sqrt(1 - p), 0, 0, sqrt(p)])
M = Matrix.eye(4)
M[0, 0], M[0, 3], M[3, 0], M[3, 3] = sqrt(1 - p), sqrt(p), -sqrt(p), sqrt(1 - p)
assert M * M.T == Matrix.eye(4) and M * psi == Matrix([1, 0, 0, 0])
r = psi * psi.T
assert [r[0, 0] + r[1, 1], r[2, 2] + r[3, 3]] == [1 - p, p] == [r[0, 0] + r[2, 2], r[1, 1] + r[3, 3]]

# CAN dropped: swap with a ground-state bath
SW = Matrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]])
o = SW * kronecker_product(rho, diag(1, 0)) * SW.T
assert o[0, 0] + o[1, 1] == 1

# majority vote
prev = R(1)
for m in range(1, 7):
    n = 2 * m + 1
    q = R(1, 4)
    err = sum(comb(n, j) * q**j * (1 - q) ** (n - j) for j in range(m + 1, n + 1))
    assert sum(comb(n, j) for j in range(m + 1)) == 2 ** (2 * m)
    assert err**2 <= (4 * q * (1 - q)) ** n and err < prev
    assert err >= q * (q / (1 - q)) ** (2 * m)   # floor lam e^{-beta Delta_B}
    prev = err
# rank r > g0 is enough for a floor; rank <= g0 gives none
ev = sorted(p_ * g / ZB for p_ in (0, R(1, 3), R(2, 3)) for g in boltz)
assert sum(ev[:6]) >= (2 - 1) * R(1, 3) * R(1, 4) > 0   # d_S=3, g0=1, r=2
assert sum(ev[:3]) == 0                                   # g0 = 2 = r
# the bound (1) is not tight: maximally mixed qubit, bath weights 1 : r
for r_ in (R(1, 100), R(1, 4), R(9, 10)):
    ev = sorted(R(1, 2) * g / (1 + r_) for g in (1, r_) for _ in (0, 1))
    assert sum(ev[:2]) == r_ / (1 + r_) > r_ / 2
print("ok F04")
