"""R244/F01 exact checks: first order, Clifford algebra, least dimension."""
from sympy import I, Matrix, eye, zeros, symbols, expand, solve
from sympy.physics.matrices import msigma

kx, ky, kz, c, K = symbols('kx ky kz c kappa', real=True)
E = symbols('E')
s = [msigma(1), msigma(2), msigma(3)]
Z, U = zeros(2), eye(2)
def blk(a, b, d, e): return Matrix.vstack(Matrix.hstack(a, b), Matrix.hstack(d, e))
al = [blk(Z, x, x, Z) for x in s]
be = blk(U, Z, Z, -U)
def anti(a, b): return (a*b + b*a).expand()

gens = al + [be]
for i, a in enumerate(gens):
    assert a.H == a
    for j, b in enumerate(gens):
        assert anti(a, b) == (2*eye(4) if i == j else zeros(4))
h = c*(al[0]*kx + al[1]*ky + al[2]*kz + be*K)
W = c**2*(kx**2 + ky**2 + kz**2 + K**2)
assert (h*h - W*eye(4)).expand() == zeros(4)
assert h.trace() == 0

# two components: no fourth anticommuting involution next to the three Pauli matrices
b = symbols('b0:4')
beta = b[0]*U + b[1]*s[0] + b[2]*s[1] + b[3]*s[2]
eqs = [e for x in s for e in anti(x, beta)]
assert solve(eqs, b, dict=True) == [{v: 0 for v in b}]

# small representations: D=1 massless (1), D=1 massive, D=2, D=3 massless (2)
for G in ([Matrix([[1]])], [s[0], s[2]], [s[0], s[1]], [s[0], s[1], s[2]]):
    n = G[0].rows
    for i, a in enumerate(G):
        for j, bb in enumerate(G):
            assert anti(a, bb) == (2*eye(n) if i == j else zeros(n))

# sum of squares identity used for first order in space
a, d, p, q = symbols('a d p q', real=True)
m = Matrix([[a, p + I*q], [p - I*q, d]])
assert expand((m*m).trace() - (a**2 + d**2 + 2*p**2 + 2*q**2)) == 0

# negative control 1: drop Hermiticity -> local, higher-degree h with the same relation
S = Matrix([[1, kx**2], [0, 1]])
h2 = (S*(c*(s[0]*kx + s[1]*ky + s[2]*kz))*S.inv()).expand()
assert (h2*h2 - c**2*(kx**2 + ky**2 + kz**2)*U).expand() == zeros(2)
assert h2.H != h2 and max(e.as_poly(kx, ky, kz).total_degree() for e in h2 if e != 0) >= 3
# negative control 2: massive, two components, non-Hermitian
h3 = c*Matrix([[kz, kx**2 + ky**2 + K**2], [1, -kz]])
assert (h3*h3 - W*U).expand() == zeros(2)
# negative control 3: a wrong sign of a generator breaks the relation
bad = c*(al[0]*kx + al[0]*ky + al[2]*kz + be*K)
assert (bad*bad - W*eye(4)).expand() != zeros(4)
print('PASS F01')
