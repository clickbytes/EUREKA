"""R244/F02 exact checks: other linear equations with the same frequency relation."""
from sympy import I, Matrix, eye, zeros, symbols, expand, conjugate
from sympy.physics.matrices import msigma

kx, ky, kz, K, E = symbols('kx ky kz kappa E', real=True)
s = [msigma(1), msigma(2), msigma(3)]
Q = E**2 - kx**2 - ky**2 - kz**2 - K**2          # units c = 1
sk = s[0]*kx + s[1]*ky + s[2]*kz
U = eye(2)

# Weyl with Majorana mass, d_t chi = sigma.grad chi + K sigma_y chi*
# as a system for (chi, chi*): i d_t Psi = H Psi
sy = s[1]
# plane wave e^{ik.x}: sigma.grad -> i sk ; conjugate equation: d_t chi* = sigma*.grad chi* + K sigma_y* chi
kv = (kx, ky, kz)
skc = sum((s[i].conjugate()*kv[i] for i in range(3)), zeros(2))
A = I*sk; B = K*sy; C = K*sy.conjugate(); D = I*skc
M = Matrix.vstack(Matrix.hstack(A, B), Matrix.hstack(C, D))
H = I*M
assert H.H.expand() == H.expand()                       # norm preserved
assert (H*H - (kx**2+ky**2+kz**2+K**2)*eye(4)).expand() == zeros(4)
# the mass term drops out of d_t(chi^dagger chi): sigma_y is antisymmetric
assert sy.T == -sy

# two-component first-order form of Klein-Gordon
w2 = kx**2+ky**2+kz**2+K**2
h = Matrix([[0, w2], [1, 0]])
assert (h*h - w2*U).expand() == zeros(2)
assert (Matrix([[1, 0], [0, w2]])*h).T == Matrix([[1, 0], [0, w2]])*h   # energy norm
# no constant positive norm: orthogonality of the two branches forces M11 = M22 = 0
m11, m22, x, y, w = symbols('m11 m22 x y w', real=True)
M2 = Matrix([[m11, x+I*y], [x-I*y, m22]])
ortho = expand((Matrix([w, 1]).H*M2*Matrix([-w, 1]))[0])
assert ortho == -m11*w**2 + 2*I*y*w + m22                 # zero for all w>=K only if m11=y=m22=0

# three components, one of them constrained (light-cone form)
pp, pm = kx + I*ky, kx - I*ky
L = Matrix([[E+kz, K, 0], [pp, 0, K], [-K, -(E-kz), pm]])
assert expand(L.det() - K*Q) == 0
def u(e): return Matrix([K, -(e+kz), -pp])
r = (L*u(E)).expand()
assert r[0] == 0 and r[1] == 0
assert expand(r[2] - (E**2 - w2)) == 0      # third row vanishes exactly on the shell
w = symbols('w', real=True)
# the two branches are orthogonal in the plain norm psi^dagger psi
o = expand((u(w).H*u(-w))[0])
assert expand(o - (K**2 + kz**2 + kx**2 + ky**2 - w**2)) == 0 and o.subs(w**2, w2) == 0
# rank of the time-derivative matrix is 2: one component has no time derivative
A0 = L.diff(E); assert A0.rank() == 2

# five-component Duffin-Kemmer (spin 0)
eta = [1, -1, -1, -1]
def beta(mu):
    b = zeros(5)
    b[4, mu] = 1
    b[mu, 4] = eta[mu]
    return b
b = [beta(m) for m in range(4)]
for a_ in range(4):
    for n_ in range(4):
        for l in range(4):
            lhs = b[a_]*b[n_]*b[l] + b[l]*b[n_]*b[a_]
            rhs = b[a_]*(eta[n_] if n_ == l else 0) + b[l]*(eta[n_] if n_ == a_ else 0)
            assert lhs == rhs
P = b[0]*E - b[1]*kx - b[2]*ky - b[3]*kz - K*eye(5)
assert expand(P.det() - K**3*Q) == 0
assert b[0].rank() == 2
# negative control: the 3x3 pencil with a wrong entry loses the relation
Lbad = Matrix([[E+kz, K, 0], [pp, 0, K], [-K, -(E-kz), pp]])
assert expand(Lbad.det() + K*Q) != 0
# local continuity of psi^dagger psi on solutions (c = 1, kappa = K), complex field
from sympy import Function, diff, symbols
x, y, z, t = symbols('x y z t', real=True)
f = Function('f')(t, x, y, z); g = Function('g')(t, x, y, z)     # g stands for f*
d = diff
u1 = [K*f, -(I*d(f, t) - I*d(f, z)), I*(d(f, x) + I*d(f, y))]
u2 = [K*g, -(-I*d(g, t) + I*d(g, z)), -I*(d(g, x) - I*d(g, y))]
rho = sum(a*b for a, b in zip(u2, u1))
L2 = d(g, t)*d(f, t) - sum(d(g, i)*d(f, i) for i in (x, y, z)) - K**2*g*f
S = [-(d(g, t)*d(f, i) + d(g, i)*d(f, t)) for i in (x, y, z)]
T = [d(g, i)*d(f, z) + d(g, z)*d(f, i) + (L2 if i == z else 0) for i in (x, y, z)]
V = [I*g*d(f, y), -I*g*d(f, x), 0]
J = [S[n] + T[n] - d(V[n], t) for n in range(3)]
cont = d(rho, t) + sum(d(J[n], i) for n, i in enumerate((x, y, z)))
on = {d(f, t, 2): sum(d(f, i, 2) for i in (x, y, z)) - K**2*f,
      d(g, t, 2): sum(d(g, i, 2) for i in (x, y, z)) - K**2*g}
assert expand(cont.doit().subs(on)) == 0
assert expand(cont.doit()) != 0              # negative control: fails off shell
# --- rotation theorem (added after review): exact ingredients
from sympy import LeviCivita, Rational, conjugate, sqrt, Poly
# every non-scalar representation of dimension <= 3 has simple helicities
S1z = Matrix(3, 3, lambda i, j: -I*LeviCivita(2, i, j))
for S3 in (s[2]/2, Matrix.diag(s[2]/2, zeros(1)), S1z):
    assert all(mult == 1 for mult in S3.eigenvals().values())
# negative control: in two spin-1/2 multiplets (dimension 4) each helicity occurs twice
assert all(mult == 2 for mult in Matrix.diag(s[2]/2, s[2]/2).eigenvals().values())
# scalar step: p(x) = ubar(x)^T M u(-x) at x = i y equals u(-iy)^dagger M u(-iy)
xr, yr = symbols('x y', real=True)
a0, a1, b0_, b1_ = symbols('a0 a1 b0 b1')
u_ = lambda v: Matrix([a0 + a1*v, b0_ + b1_*v])
ubar = lambda v: Matrix([conjugate(a0) + conjugate(a1)*v, conjugate(b0_) + conjugate(b1_)*v])
lhs = (ubar(I*yr).T*u_(-I*yr))[0]
rhs = (u_(-I*yr).H*u_(-I*yr))[0]
assert expand(lhs - rhs) == 0
# negative control: the two-component Klein-Gordon eigenvector (E,1) is not orthogonal in a constant norm
assert expand((Matrix([[xr, 1]])*Matrix([-xr, 1]))[0]) == 1 - xr**2
# but that model keeps a positive norm WITH derivatives, M(k) = h^dagger h + omega^2
q_ = symbols('q', real=True)
h2c = Matrix([[kz, q_], [1, -kz]])                 # q = kx^2 + ky^2 + kappa^2
om2 = q_ + kz**2
Mk = h2c.T*h2c + om2*U
assert (h2c*h2c - om2*U).expand() == zeros(2)
assert (Mk*h2c - (Mk*h2c).T).expand() == zeros(2)
print('PASS F02')
