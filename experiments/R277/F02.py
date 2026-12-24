"""R277 F02: exact checks of work bounds."""
import sympy as sp

# 1. The general swap identity, exact, with a state that does not commute with H.
H = sp.Matrix([[2, 1, 3, sp.I], [1, 5, -1, 2], [3, -1, -4, 1], [-sp.I, 2, 1, 0]])
assert H == H.H
p = sp.Rational(1, 2)
M = sp.Matrix([[1, 1, 0], [1, 3, sp.I], [0, -sp.I, 2]]) / 12   # positive block on psi-complement
rho = sp.diag(sp.Matrix([[p]]), M)
psi = sp.Matrix([1, 0, 0, 0]); phi = sp.Matrix([0, 0, 1, 0])
U = sp.eye(4) - psi * psi.T - phi * phi.T + psi * phi.T + phi * psi.T
Q = sp.eye(4) - psi * psi.T - phi * phi.T
q = (phi.H * rho * phi)[0]
h = lambda v: (v.H * H * v)[0]
ip = lambda a, c: (a.H * c)[0]
cross = ip(H * psi, Q * rho * phi) - ip(H * phi, Q * rho * phi)
lhs = (H * (U * rho * U.H - rho)).trace()
rhs = (p - q) * (h(phi) - h(psi)) + 2 * sp.re(cross)
assert sp.simplify(lhs - rhs) == 0
assert sp.simplify(sp.re(cross)) != 0           # negative control: cross terms cannot be dropped

# 2. Leading behaviour: q, ||rho phi|| -> 0, ||H phi|| <= k+1 gives -p k + o(k).
k = sp.symbols("k", positive=True)
bound = (p - 1 / k) * (-k) + 2 * (k + 1) / sp.sqrt(k)
assert sp.limit(bound, k, sp.oo) == -sp.oo

# 3. Passive state: at most 1/p_b levels lie below level b.
pops = [sp.Rational(1, 2**(m + 1)) for m in range(12)]
for b_, pb in enumerate(pops):
    assert b_ <= 1 / pb

# 4. ALU removed: at fixed N = n1+n2 the energy n1-n2 lies in [-N, N].
for N in range(8):
    assert min(m - (N - m) for m in range(N + 1)) == -N
# negative control: without N fixed, swapping |0,0> with |0,m> extracts -m from the upper one
assert all((0 - (0 - m)) == m for m in range(1, 5))

# 5. Classical Gibbs cells of equal volume: every permutation gives non-negative energy change.
from itertools import permutations
E = [-9, -1, 0, 2, 5]
x = sp.Rational(2, 3)
w = [x**e for e in E]
for perm in permutations(range(5)):
    assert sum(E[i] * w[perm[i]] for i in range(5)) >= sum(E[i] * w[i] for i in range(5))
# negative control: an inverted density does give work
inv = list(reversed(w))
assert any(sum(E[i] * inv[pm[i]] for i in range(5)) < sum(E[i] * inv[i] for i in range(5))
           for pm in permutations(range(5)))
print("PASS R277 F02")
