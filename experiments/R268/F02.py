"""R268 F02: exact checks for two constants."""
import sympy as sp


def exchange_possible(l1, l2, extra=0, d=3):
    """Is there S commuting with G1+G2 and with the free energy that changes G1?"""
    states = [(i, j) for i in range(d) for j in range(d)]
    G = [i+j for i, j in states]
    E = [l1*i + l2*j + extra*i*j for i, j in states]
    # S_{fi} may be nonzero only if both diagonal quantities agree
    return any(f[0] != i[0]
               for a, f in enumerate(states) for b, i in enumerate(states)
               if G[a] == G[b] and E[a] == E[b])


for l1, l2 in [(1, 2), (2, 3), (1, sp.Rational(101, 100)), (5, 1)]:
    assert not exchange_possible(l1, l2, d=4)
assert exchange_possible(1, 1)                     # control: equal constants
assert exchange_possible(1, 2, extra=-1)           # non-additive energy (no ADE)

# no SEP: permanent coupling, energy exactly conserved, exchange occurs
l1, l2, w1, w2, g = 1, 2, 2, 1, 1
assert l1*w1 == l2*w2
K = sp.Matrix([[w1, g], [g, w2]])
E0 = sp.diag(l1*w1, l2*w2)
assert K*E0 - E0*K == sp.zeros(2)
t = sp.symbols('t', real=True)
# exp(-iKt) = e^{-i m t} (cos(W t) - i sin(W t) M/W)
m = sp.Rational(w1+w2, 2)
M = K - m*sp.eye(2)
W = sp.sqrt(5)/2
assert sp.simplify(M*M - W**2*sp.eye(2)) == sp.zeros(2)
U = sp.exp(-sp.I*m*t)*(sp.cos(W*t)*sp.eye(2) - sp.I*sp.sin(W*t)*M/W)
assert sp.simplify(U.diff(t) + sp.I*K*U) == sp.zeros(2)
assert U.subs(t, 0) == sp.eye(2)
P = sp.simplify(U[1, 0]*sp.conjugate(U[1, 0]))
assert sp.simplify(P - sp.Rational(4, 5)*sp.sin(W*t)**2) == 0

# no CON: a swap keeps G1+G2 and changes the energy when l1 != l2
assert 1*1 + 2*0 != 1*0 + 2*1

# probe proposition: f((n+1)w) - f(nw) = l w for each linked pair
l, w = sp.symbols('l w', positive=True)
b = sp.symbols('b')
for n in range(4):
    fn, fn1 = sp.symbols('f%d f%d' % (n, n+1))
    sol = sp.solve(fn1 + l*(b-w) - fn - l*b, fn1)
    assert sol == [fn + l*w]

# deterministic classical partner: atom outcome random, field energy one number
Ea, F_in, p = sp.Integer(1), sp.Integer(10), sp.Rational(1, 3)
F_out = F_in - p*Ea                        # mean-value back reaction
assert p*(Ea + F_out) + (1-p)*F_out == F_in          # mean conserved
assert Ea + F_out != F_in and F_out != F_in          # no run conserved

# mean-field: same density matrix, different field force
sx = sp.Matrix([[0, 1], [1, 0]])
kets_x = [sp.Matrix([1, s])/sp.sqrt(2) for s in (1, -1)]
kets_z = [sp.Matrix([1, 0]), sp.Matrix([0, 1])]
rho = lambda ks: sp.simplify(sum((k*k.T for k in ks), sp.zeros(2))/2)
force = lambda ks: sorted(sp.simplify((k.T*sx*k)[0]) for k in ks)
assert rho(kets_x) == rho(kets_z)
assert force(kets_x) == [-1, 1] and force(kets_z) == [0, 0]
# general statement: all constants equal iff the transfers have rank N-1
def free_constants(rows):
    return len(sp.Matrix(rows).nullspace())

# one vertex a b c^dag, omega = (1, 1, 2), energy only: two free constants
rows = [[-1, -1, 2], [1, 1, 1]]
assert sp.Matrix(rows)*sp.Matrix([1, 3, 2]) == sp.Matrix([0, 6])   # second row is the all-ones test
assert sp.Matrix([[-1, -1, 2]])*sp.Matrix([1, 3, 2]) == sp.Matrix([0])
assert free_constants([[-1, -1, 2]]) == 2
# a second independent vertex restores one constant
assert free_constants([[-1, -1, 2], [-2, 0, 2]]) == 1
assert sp.Matrix([[-1, -1, 2], [-2, 0, 2]]).nullspace()[0] == sp.Matrix([1, 1, 1])
# one noncollinear vertex: k3 = k1 + k2, omega3 = omega1 + omega2; energy, k_x, k_y rows
assert free_constants([[-1, -1, 2], [-1, 0, 1], [0, -1, 1]]) == 1
assert sp.Matrix([[-1, -1, 2], [-1, 0, 1], [0, -1, 1]]).rank() == 2

# reversible classical partner: a shifted copy of a bounded-below spectrum is not equal
levels = {sp.Integer(n) for n in range(6)}
for gain in (1, -1, sp.Rational(1, 2)):
    assert min(n + gain for n in levels) != min(levels)
Hq, u = sp.diag(0, 1, 3), sp.Symbol('g')
assert sp.solve((Hq + u*sp.eye(3)).trace() - Hq.trace(), u) == [0]
print('F02 ok')
