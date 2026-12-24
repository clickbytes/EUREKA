"""R261 F02: the sixteen bilinears under Theta psi = i gamma5 psi*(-x)."""
from sympy import Matrix, BlockMatrix, eye, zeros, diag, I, conjugate

s0, Z = eye(2), zeros(2)
pauli = (Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]), diag(1, -1))
g = [Matrix(BlockMatrix([[s0, Z], [Z, -s0]]))]+[Matrix(BlockMatrix([[Z, p], [-p, Z]])) for p in pauli]
g5 = I*g[0]*g[1]*g[2]*g[3]
G = [(eye(4), 0), (I*g5, 0)]+[(x, 1) for x in g]+[(x*g5, 1) for x in g]
G += [(I/2*(g[a]*g[b]-g[b]*g[a]), 2) for a in range(4) for b in range(a+1, 4)]
assert len(G) == 16 and Matrix([list(x) for x, _ in G]).rank() == 16
M = g5
assert M*M.H == eye(4)
for Gm, n in G:
    H = g[0]*Gm
    assert H.H == H
    # -M^T H M^* = (-1)^n H  (the minus sign is Fermi statistics)
    assert -M.T*H*M.conjugate() == (-1)**n*H
    # negative control: commuting spinors give the opposite sign
    assert M.T*H*M.conjugate() != (-1)**n*H
# negative control: another M fails
assert any(-(g5*g[0]).T*(g[0]*Gm)*(g5*g[0]).conjugate() != (-1)**n*(g[0]*Gm) for Gm, n in G)
# commuting spinors: M^T M^* = (M^dagger M)^T cannot equal -1 (its trace is a sum of squares)
from sympy import symbols, expand
N_ = Matrix(2, 2, symbols('n0:4'))
assert expand((N_.T*N_.conjugate()).trace() - sum(v*conjugate(v) for v in N_)) == 0
# charge conjugate field transforms with the same rule for phase i
C = I*g[2]*g[0]
U = C*g[0].T
assert U*U.conjugate() == eye(4)
for eta, ok in ((I, True), (1, False)):
    assert (U.conjugate()*conjugate(eta)*M.conjugate() == eta*M*U.conjugate()) is ok
# neutral scalar: no phase eta=+-1 keeps both i g phi^3 and J phi
for eta in (1, -1):
    cubic_ok = (-I)*eta**3 == I
    linear_ok = eta == 1
    assert not (cubic_ok and linear_ok)
# the coupling g(x) is invariant under a boost and not even
from sympy import Heaviside, Rational
def gx(t, z):
    return Heaviside(t)*Heaviside(t*t-z*z)
ch, sh = Rational(5, 3), Rational(4, 3)
for t, z in ((2, 1), (-2, 1), (1, 2), (3, -1)):
    assert gx(ch*t+sh*z, sh*t+ch*z) == gx(t, z)
assert gx(2, 1) == 1 and gx(-2, -1) == 0
print('PASS R261 F02')
