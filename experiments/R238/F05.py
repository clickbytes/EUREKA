"""R238/F05: exact checks of charges, long range and the shell."""
from itertools import product, permutations
from sympy import Rational as R, binomial

# brute-force count of the lattice gas bath
N = 6
sites = [(0, 0), (0, 1), (1, 1)]
count = {}
for c in product(sites, repeat=N):
    key = (sum(s[0] for s in c), sum(s[1] for s in c))
    count[key] = count.get(key, 0) + 1
assert all(v == binomial(N, q) * binomial(q, e) for (e, q), v in count.items())
E, Q = 2, 4
W = lambda e, q: binomial(N, Q - q) * binomial(Q - q, E - e)
assert R(W(1, 1), W(0, 1)) == R(E, Q - E)
assert R(W(0, 1), W(0, 0)) == R(Q - E, N - Q + 1) != 1  # equal energy, unequal weight

# all-to-all coupling: the cross term does not shrink
J = 1
for n in (4, 40, 400):
    H = lambda M: -R(J * M * M, 2 * n)
    M1 = M2 = n // 2
    cross = H(M1 + M2) - H(M1) - H(M2)
    assert cross == -R(J * M1 * M2, n) and cross == H(M1) + H(M2)

# one orbit: the only invariant weights are constant; two orbits: not
def orbits(p):
    seen, out = set(), 0
    for i in range(len(p)):
        if i not in seen:
            out += 1
            while i not in seen:
                seen.add(i)
                i = p[i]
    return out
assert orbits((1, 2, 3, 0)) == 1
assert orbits((0, 1, 2, 3)) == 4  # identity: every weight stationary
print("PASS F05")
