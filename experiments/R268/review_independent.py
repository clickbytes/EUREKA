"""R268 reviewer checks. Exact identities on finite or symbolic examples."""
import sympy as sp

w = sp.symbols('omega', positive=True)
h = sp.symbols('h', positive=True)

# Wigner family: build an orthonormal ladder and test E = lambda G (lambda = 1)
N = 10
c = [0]
for n in range(N):
    c.append(sp.expand(2*(n + h) - c[n]))
assert all(c[n].subs(h, sp.Rational(1, 7)) > 0 for n in range(1, N))
a = sp.zeros(N)
for n in range(1, N):
    a[n-1, n] = sp.sqrt(c[n])
E = (w/2)*(a*a.T + a.T*a)
for n in range(N-1):
    assert sp.expand(E[n, n] - w*(n + h)) == 0
# NOO (E0 = 0) means h = 0, and then the first rung has zero norm
assert c[1].subs(h, 0) == 0 and E[0, 0].subs(h, 0) == 0

# commuting amplitude plus irreducibility: dimension one, U* z U = z
z, th = sp.symbols('z theta')
assert sp.simplify(sp.exp(sp.I*th)*z*sp.exp(-sp.I*th) - z) == 0

# Koopman form: amplitude equation holds, energy is a zero mode of G
x, p = sp.symbols('x p', real=True)
G = lambda f: -sp.I*(p*sp.diff(f, x) - w**2*x*sp.diff(f, p))
A = (w*x + sp.I*p)/sp.sqrt(2*w)
f = sp.Function('f')(x, p)
assert sp.expand(G(A*f) - A*G(f) + w*A*f) == 0
H = (p**2 + w**2*x**2)/2
assert sp.expand(G(H)) == 0
for n in range(1, 4):
    assert sp.expand(G(A**n*H) + n*w*A**n*H) == 0

# two systems: the only transfer is zero when the constants differ
d1, d2, d3, l1, l2, l3 = sp.symbols('d1 d2 d3 l1 l2 l3')
assert sp.Matrix([[1, 1], [l1, l2]]).det() == l2 - l1
# three systems: a nonzero transfer always exists
d = (l3 - l2, l1 - l3, l2 - l1)
assert sp.expand(sum(d)) == 0
assert sp.expand(l1*d[0] + l2*d[1] + l3*d[2]) == 0

# explicit three-mode countermodel, omega = (1,1,2), lambda = (1,3,2)
low = sp.Matrix([[0, 1], [0, 0]])
I2 = sp.eye(2)
K = sp.kronecker_product
ma, mb, mc = K(low, I2, I2), K(I2, low, I2), K(I2, I2, low)
na, nb, nc = ma.T*ma, mb.T*mb, mc.T*mc
V = ma*mb*mc.T + (ma*mb*mc.T).T
G0 = na + nb + 2*nc
E0 = 1*na + 3*nb + 2*2*nc
assert V != sp.zeros(8)
assert G0*V - V*G0 == sp.zeros(8)
assert E0*V - V*E0 == sp.zeros(8)
for n_i in (na, nb, nc):
    assert n_i*V - V*n_i != sp.zeros(8)      # every mode exchanges energy
# control: a two-mode exchange with unequal constants breaks conservation
W = ma*mb.T + (ma*mb.T).T
assert (na + nb)*W - W*(na + nb) == sp.zeros(8)
assert (na + 3*nb)*W - W*(na + 3*nb) != sp.zeros(8)

# permanent coupling: E1 + E2 commutes with G on the whole two-level pair
s = low
q1, q2 = K(s.T*s, I2), K(I2, s.T*s)
g = sp.symbols('g', positive=True)
X = K(s, s.T) + K(s.T, s)
Gp = 2*q1 + 1*q2 + g*X
Ep = 1*2*q1 + 2*1*q2
assert Gp*Ep - Ep*Gp == sp.zeros(4)

# transitions
M = 12
b = sp.zeros(M)
for n in range(1, M):
    b[n-1, n] = sp.sqrt(n)
num = sp.diag(*range(M))
for k in (1, 2, 3):
    assert (num*b**k - b**k*num + k*b**k).expand() == sp.zeros(M)
    col = ((b + b.T)**k)[:, 5]
    assert {i - 5 for i in range(M) if sp.expand(col[i]) != 0} == set(range(-k, k+1, 2))

# cavity frequencies for general h
r = [sp.sqrt(c[n]/c[1]) for n in range(1, 5)]
want = [1, 1/sp.sqrt(h), sp.sqrt((1+h)/h), sp.sqrt(2/h)]
assert all(sp.simplify(u**2 - v**2) == 0 for u, v in zip(r, want))

# register: users of the removed entries after substitution.
# Copied by hand on 2026-12-24 from reconstruction/README.md at commit 4beab06
# (section "What remains after substitution"). The generated page is not read.
users = {
    'QNT': {'FR04', 'FR05', 'FR20', 'FR43'},
    'SPC': {'FR04', 'FR05', 'FR20', 'FR43'},
    'CNT': {'FR04', 'FR05', 'FR43'},
    'OSP': {'FR20'},
    'NOO': {'FR20'},
}
assert {'FR05', 'FR43'} <= users['SPC'] & users['CNT']
# FR43's own verdicts (premises.json, same commit): QNT redundant, floor = FLO
fr43 = {'LNE': 'NEEDED', 'WAV': 'NEEDED', 'FLO': 'NEEDED', 'SHW': 'NEEDED',
        'BOR': 'NEEDED', 'QNT': 'REDUNDANT'}
assert fr43['QNT'] == 'REDUNDANT' and fr43['FLO'] == 'NEEDED'
new = {'EGN', 'AEQ', 'OEN', 'IRR', 'SPV', 'JSS', 'MON'}
assert len(new - {'CNT', 'OSP'}) - len({'CNT', 'OSP'}) == 5
assert len(new) - len({'CNT', 'OSP', 'SPC'}) == 4

# second round: rank theorem, both directions
def only_equal(transfers):
    """Is (1,...,1) the only direction orthogonal to all transfers?"""
    M = sp.Matrix(transfers)
    assert M*sp.ones(M.cols, 1) == sp.zeros(M.rows, 1)     # G0 conserved
    return M.rank() == M.cols - 1

assert only_equal([[-1, 1, 0, 0], [0, -1, 1, 0], [0, 0, -1, 1]])
T = [[-1, 1, 0, 0], [0, 0, -1, 1]]                          # two separate pairs
assert not only_equal(T)
mu = sp.Matrix([1, 1, -1, -1])
assert sp.Matrix(T)*mu == sp.zeros(2, 1)
assert all(1 + sp.Rational(1, 2)*m > 0 for m in mu)         # positive constants
# one three-wave vertex type at two different frequency pairs gives rank 2
assert only_equal([[-1, -1, 2], [-1, -2, 3]])

# zero of energy: c_E = lambda omega h removes the offset, steps unchanged
levels = [w*(n + h) - w*h for n in range(5)]
assert levels[0] == 0
assert all(sp.expand(levels[n+1] - levels[n] - w) == 0 for n in range(4))

# reversible partner needs a lower bound: on a two-sided ladder a shift adds one
n = sp.symbols('n', integer=True)
assert (n + 1) - n == 1                     # S* N S = N + 1 on all of Z
# with a lowest level 0, a copy N + g has lowest level g, so g = 0
g = sp.symbols('g')
assert sp.solve(sp.Eq(0 + g, 0), g) == [0]

print('PASS R268 review')
