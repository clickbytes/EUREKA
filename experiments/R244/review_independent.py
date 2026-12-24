"""Independent reviewer checks for R244 (FR22). Exact symbolic identities only."""
from sympy import (I, Matrix, Rational, Function, eye, zeros, symbols, sqrt, diff, expand,
                   factor_list, linsolve, LeviCivita, kronecker_product as kron)
from sympy.physics.matrices import msigma

s = [msigma(1), msigma(2), msigma(3)]
kx, ky, kz = k = symbols('kx ky kz', real=True)
K = symbols('kappa', positive=True)
E = symbols('E')

def zero(M):
    return all(expand(e) == 0 for e in M)

# R1. Rotation-covariant couplings, linear in k, spin 0 <-> spin 1/2: none.
# A: C^2 -> C (one 1x2 matrix per k component); invariance: A_i S_a = i eps_{aij} A_j
c = symbols('c0:6')
A = [Matrix([[c[2*i], c[2*i+1]]]) for i in range(3)]
eqs = []
for a in range(3):
    for i in range(3):
        eqs += list(A[i]*s[a]/2 - sum((-I*LeviCivita(a, i, j)*A[j] for j in range(3)), zeros(1, 2)))
assert list(linsolve(eqs, c))[0] == (0,)*6
# negative control: spin 0 <-> spin 1 has the invariant coupling k.V
S1 = [Matrix(3, 3, lambda i, j: -I*LeviCivita(a, i, j)) for a in range(3)]
Ad = [eye(3)[i, :] for i in range(3)]
for a in range(3):
    for i in range(3):
        assert zero(Ad[i]*S1[a] - sum((-I*LeviCivita(a, i, j)*Ad[j] for j in range(3)), zeros(1, 3)))

# R2. In every non-scalar representation of dimension <= 3 each helicity occurs once.
for S3 in (s[2]/2, Matrix.diag(s[2]/2, zeros(1)), S1[2]):
    assert all(m == 1 for m in S3.eigenvals().values())
# A one-component sector gives rows a(k) E + b(k) = 0. They cannot hold on E = +-omega:
# that would need b^2 = a^2 (k^2 + K^2), and k^2 + K^2 is not a square.
fl = factor_list(kz**2 + K**2, extension=I)[1]
assert len(fl) == 2 and all(m == 1 for _, m in fl)
# Scalar multiplets, derivative-free norm: |v(q)|^2 = (q + K^2)|w(q)|^2, q = k^2.
# At q = -2 K^2 the factor is negative, so v = w = 0 there, hence identically.
q = symbols('q', real=True)
assert (q + K**2).subs(q, -2*K**2).is_negative

# R3. Galilean, first order, spin-1/2 label, minimal coupling: g = 0.
x, y, z, t = X = symbols('x y z t', real=True)
ch, hb, m = symbols('q hbar m', nonzero=True)
phi = Function('phi')(*X)
Av = [Function(n)(*X) for n in ('Ax', 'Ay', 'Az')]
def F(tag):
    return Matrix([Function(tag + str(a))(*X) for a in range(2)])
def Pi(i, v):
    return -I*hb*v.diff(X[i]) - ch*Av[i]*v
def Ep(v):
    return I*hb*v.diff(t) - ch*phi*v
f, chi = F('f'), [F('c0'), F('c1'), F('c2')]
row1 = Ep(f) + sum((Pi(i, chi[i]) for i in range(3)), zeros(2, 1))
row2 = [Pi(i, f) + 2*m*chi[i] for i in range(3)]
sol = [-Pi(i, f)/(2*m) for i in range(3)]
elim = Ep(f) + sum((Pi(i, sol[i]) for i in range(3)), zeros(2, 1))
kin = sum((Pi(i, Pi(i, f)) for i in range(3)), zeros(2, 1))/(2*m)
assert zero(elim - (Ep(f) - kin))                       # no sigma.B term
# Galilei boost: E -> E - v.p + m v^2/2, p -> p - m v, chi -> chi + v phi/2
v = symbols('v0:3')
v2 = sum(a*a for a in v)
chib = [chi[i] + v[i]*f/2 for i in range(3)]
r2 = [Pi(i, f) - m*v[i]*f + 2*m*chib[i] for i in range(3)]
assert all(zero(r2[i] - row2[i]) for i in range(3))
r1 = (Ep(f) - sum((v[i]*Pi(i, f) for i in range(3)), zeros(2, 1)) + m*v2/2*f
      + sum((Pi(i, chib[i]) - m*v[i]*chib[i] for i in range(3)), zeros(2, 1)))
assert zero(r1 - (row1 - sum((v[i]*row2[i]/2 for i in range(3)), zeros(2, 1))))

# R4. Pauli term sigma^{mu nu} F_{mu nu}: covariant under all six Lorentz generators.
Z, U = zeros(2), eye(2)
blk = lambda a, b, c_, d: Matrix.vstack(Matrix.hstack(a, b), Matrix.hstack(c_, d))
g = [blk(U, Z, Z, -U)] + [blk(Z, a, -a, Z) for a in s]
eta = Matrix.diag(1, -1, -1, -1)
sig = [[I*(g[a]*g[b] - g[b]*g[a])/2 for b in range(4)] for a in range(4)]
e = symbols('F0:6')
Fm = zeros(4)
pairs = [(a, b) for a in range(4) for b in range(a+1, 4)]
for val, (a, b) in zip(e, pairs):
    Fm[a, b], Fm[b, a] = val, -val
def sF(G):
    return sum((sig[a][b]*G[a, b] for a in range(4) for b in range(4)), zeros(4))
for a, b in pairs:
    w = zeros(4)
    w[a, b], w[b, a] = 1, -1                             # omega_{ab}
    L = eta*w                                            # x'^mu = (1 + eps L) x
    dS = -I*sum((sig[p][r]*w[p, r] for p in range(4) for r in range(4)), zeros(4))/4
    dF = -(L.T*Fm + Fm*L)
    assert zero(sF(dF) + sF(Fm)*dS - dS*sF(Fm))
    assert not zero(sF(dF))                              # negative control

# R5. Three-component model: solving the constraint puts derivatives into the norm.
pp = kx + I*ky
u0, u1 = symbols('u0 u1')
u2 = -pp*u0/K
u0b, u1b = symbols('u0b u1b')
norm = u0b*u0 + u1b*u1 + (-(kx - I*ky)*u0b/K)*u2
assert expand(norm - ((1 + (kx**2 + ky**2)/K**2)*u0b*u0 + u1b*u1)) == 0

# R6. Both signs for a singular system: three components, rank of the E-matrix 2.
Lc = Matrix([[E + kz, K, 0], [pp, 0, K], [-K, -(E - kz), kx - I*ky]])
assert Lc.diff(E).rank() == 2
w2 = kx**2 + ky**2 + kz**2 + K**2
assert Lc.det().subs(E, sqrt(w2)).expand() == 0 and Lc.det().subs(E, -sqrt(w2)).expand() == 0

# R7. Copies: with rotations acting also on the copy index (spin j), the Dirac-spin moment
# gives g = 2<S.J>/J(J+1), which is not 2. Example j = 1, J = 1/2.
J, sD, j = Rational(1, 2), Rational(1, 2), 1
gJ = 2*(J*(J+1) + sD*(sD+1) - j*(j+1))/(2*J*(J+1))
assert gJ == -Rational(2, 3)
T = [kron(U, S1[a]) for a in range(3)]
Sd = [kron(s[a]/2, eye(3)) for a in range(3)]
Jt = [Sd[a] + T[a] for a in range(3)]
J2 = sum((M*M for M in Jt), zeros(6))
P = (J2 - Rational(15, 4)*eye(6))/(Rational(3, 4) - Rational(15, 4))   # projector on J = 1/2
assert zero(P*P - P) and P.trace() == 2
assert zero(P*Sd[2]*P - (gJ/2)*P*Jt[2]*P)

# --- second round ---
# R8. The two-component model keeps a positive conserved norm with derivatives (G4).
w_ = kx**2 + ky**2 + K**2
om2 = w_ + kz**2
h2 = Matrix([[kz, w_], [1, -kz]])
Mk = h2.T*h2 + om2*eye(2)                              # positive: h^T h >= 0, om2 > 0
assert zero(h2*h2 - om2*eye(2)) and zero(Mk*h2 - h2.T*Mk)

# R9. SPN with n = 4: only scalars commute with alpha_i and beta, so the spin action is fixed.
al = [blk(Z, a, a, Z) for a in s]
be = blk(U, Z, Z, -U)
m_ = symbols('m0:16')
Mm = Matrix(4, 4, m_)
sol4 = list(linsolve([e_ for G in al + [be] for e_ in Mm*G - G*Mm], m_))[0]
C = Mm.subs(dict(zip(m_, sol4)))
assert zero(C - C[0, 0]*eye(4))

# R10. Attempt on the rotation theorem: the light-cone kernel is not even in s = k_z,
# so it cannot be read as three rotation scalars.
ker = lambda sz: Matrix([K, -(E + sz), 0])
sz = symbols('s', real=True)
assert zero(Lc.subs({kx: 0, ky: 0, kz: sz})*ker(sz) - Matrix([0, 0, E**2 - sz**2 - K**2]))
assert not zero(ker(sz).cross(ker(-sz)))

# R11. Copy spin: B.Sigma mixes total spin 1/2 with 3/2, which are degenerate at rest.
assert not zero((eye(6) - P)*Sd[2]*P)

print('PASS R244 review')
