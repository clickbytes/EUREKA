"""R244/F04 exact checks: g=2, Pauli term, second-order family, Galilean route."""
from sympy import I, Matrix, eye, zeros, symbols, Function, diff, expand, LeviCivita, Rational
from sympy.physics.matrices import msigma

x, y, z, t = symbols('x y z t', real=True)
q, hb, c, m, a, kap = symbols('q hbar c m a kappa')
X = (x, y, z)
phi = Function('phi')(t, x, y, z)
A = [Function(n)(t, x, y, z) for n in ('Ax', 'Ay', 'Az')]
s = [msigma(1), msigma(2), msigma(3)]; U = eye(2); Z = zeros(2)
B = [diff(A[2], y) - diff(A[1], z), diff(A[0], z) - diff(A[2], x), diff(A[1], x) - diff(A[0], y)]
Ef = [-diff(phi, X[i]) - diff(A[i], t) for i in range(3)]

def zero(v): return all(expand(e) == 0 for e in v)
def f(n, tag): return Matrix([Function(tag + str(i))(t, x, y, z) for i in range(n)])
def pi_(i, v): return -I*hb*v.diff(X[i]) - q*A[i]*v
def sp(v): return sum((s[i]*pi_(i, v) for i in range(3)), zeros(v.rows, 1))
def pi2(v): return sum((pi_(i, pi_(i, v)) for i in range(3)), zeros(v.rows, 1))
def Ep(v): return I*hb*v.diff(t) - q*phi*v
def sB(v): return sum((s[i]*v*B[i] for i in range(3)), zeros(v.rows, 1))
def sE(v): return sum((s[i]*v*Ef[i] for i in range(3)), zeros(v.rows, 1))

chi = f(2, 'f')
assert zero(sp(sp(chi)) - pi2(chi) + q*hb*sB(chi))
# Dirac in chiral form <=> two-component second order
lhs = Ep(Ep(chi) - c*sp(chi)) + c*sp(Ep(chi) - c*sp(chi))
def second(v, k): return Ep(Ep(v)) - c**2*pi2(v) + k*(q*hb*c**2*sB(v) - I*hb*q*c*sE(v))
assert zero(lhs - second(chi, 1))
# negative control: the wrong sign of the E term fails
assert not zero(lhs - (second(chi, 1) + 2*I*hb*q*c*sE(chi)))
# second order: two orderings of the same free operator
assert zero(kap*sp(sp(chi)) + (1-kap)*pi2(chi) - (pi2(chi) - kap*q*hb*sB(chi)))
# free limit is independent of kappa
free = {A[0]: 0, A[1]: 0, A[2]: 0, phi: 0}
d = (second(chi, kap) - second(chi, 0)).subs(free).doit()
assert zero(d)

# Galilean (Levy-Leblond): E' phi + sigma.pi chi = 0, sigma.pi phi + 2m chi = 0
chi2 = f(2, 'g')
row1 = Ep(chi) + sp(chi2)
row2 = sp(chi) + 2*m*chi2
elim = Ep(chi) + sp(-sp(chi)/(2*m))
assert zero(elim - (Ep(chi) - pi2(chi)/(2*m) + q*hb/(2*m)*sB(chi)))
v = symbols('v0:3')
sv = sum((s[i]*v[i] for i in range(3)), zeros(2))
v2 = sum(vi**2 for vi in v)
vp = lambda w: sum((v[i]*pi_(i, w) for i in range(3)), zeros(2, 1))
chib = chi2 + sv*chi/2
r2 = sp(chi) - m*sv*chi + 2*m*chib
assert zero(r2 - row2)
r1 = Ep(chi) - vp(chi) + m*v2/2*chi + sp(chib) - m*sv*chib
assert zero(r1 - (row1 - sv*row2/2))

# Pauli term: matrices and symmetries
blk = lambda p, r, u_, w: Matrix.vstack(Matrix.hstack(p, r), Matrix.hstack(u_, w))
al = [blk(Z, k, k, Z) for k in s]; be = blk(U, Z, Z, -U)
Sg = [blk(k, Z, Z, k) for k in s]
g0 = be; g = [g0] + [g0*al[i] for i in range(3)]
Bs = symbols('B1:4', real=True); Es = symbols('E1:4', real=True)
eta = [1, -1, -1, -1]
F = zeros(4)   # F_{mu nu}
for i in range(3):
    F[0, i+1] = Es[i]/c; F[i+1, 0] = -Es[i]/c
for i in range(3):
    for j in range(3):
        F[i+1, j+1] = -sum(LeviCivita(i+1, j+1, k+1)*Bs[k] for k in range(3))
sig = [[I*(g[mu]*g[nu] - g[nu]*g[mu])/2 for nu in range(4)] for mu in range(4)]
sF = sum((sig[mu][nu]*F[mu, nu] for mu in range(4) for nu in range(4)), zeros(4))
SB = sum((Sg[i]*Bs[i] for i in range(3)), zeros(4))
aE = sum((al[i]*Es[i] for i in range(3)), zeros(4))
pauli = a*q*hb/(4*m)*be*sF
assert zero(pauli - (-a*q*hb/(2*m)*be*SB + I*a*q*hb/(2*m*c)*be*aE))
herm = (-be*SB/(2*m) + I*be*aE/(2*m*c))
assert zero(herm.subs({c: 1, m: 1}).H - herm.subs({c: 1, m: 1}))
def term(Bv, Ev):
    return (-be*sum((Sg[i]*Bv[i] for i in range(3)), zeros(4))
            + I*be*sum((al[i]*Ev[i] for i in range(3)), zeros(4)))
T0 = term(Bs, Es); neg = lambda w: [-e for e in w]
# parity: B even, E odd
assert zero(be*term(Bs, neg(Es))*be - T0)
# time reversal psi -> U psi*, E even, B odd
Ut = I*Sg[1]
assert zero(Ut*term(neg(Bs), Es).conjugate()*Ut.inv() - T0)
# charge conjugation psi -> M psi*: -M H(q)^* M^-1 = H(-q), field fixed
Mc = I*g[2]
assert zero(-Mc*(q*T0).conjugate().subs(q.conjugate(), q)*Mc.inv() - (-q)*T0)
assert zero(-Mc*be.conjugate()*Mc.inv() - be)
for i in range(3):
    assert zero(Mc*al[i].conjugate()*Mc.inv() - al[i])
# Lorentz: a boost and a rotation of F leave beta*sigma.F covariant
def inv_ok(L, S):
    # psi' = S psi, F'_{mn} = (L^-1)^a_m (L^-1)^b_n F_ab ; need S^-1 sigma.F' S = sigma.F
    Li = L.inv()
    Fp = Li.T*F*Li
    sFp = sum((sig[mu][nu]*Fp[mu, nu] for mu in range(4) for nu in range(4)), zeros(4))
    return zero((S.inv()*sFp*S - sF).applyfunc(lambda e: e.expand()))
L = eye(4); L[0, 0] = L[1, 1] = Rational(5, 3); L[0, 1] = L[1, 0] = -Rational(4, 3)
# cosh(eta)=5/3, sinh(eta)=4/3: cosh(eta/2)=2/sqrt(3), sinh(eta/2)=1/sqrt(3)
from sympy import sqrt
S = 2/sqrt(3)*eye(4) - al[0]/sqrt(3)
assert inv_ok(L, S)
assert not inv_ok(L, eye(4))   # negative control
# g factor read off the upper block
g_of = lambda coeff_sigma_B: -coeff_sigma_B/(q*hb/(4*m))
assert (g_of(-q*hb/(2*m)*(1+a))).expand() == 2 + 2*a
up = (-q*hb/(2*m)*SB + pauli.subs(Es[0], 0).subs(Es[1], 0).subs(Es[2], 0))[:2, :2]
assert zero(up + q*hb/(2*m)*(1+a)*sum((s[i]*Bs[i] for i in range(3)), zeros(2)))

# three-component constrained form under minimal coupling: moment along the fixed z axis
w = f(1, 'u')
pp = lambda v_: pi_(0, v_) + I*pi_(1, v_)
pm = lambda v_: pi_(0, v_) - I*pi_(1, v_)
u1 = -(Ep(w) + pi_(2, w))/m
u2 = -pp(w)/m
r3 = -m*w - (Ep(u1) - pi_(2, u1)) + pm(u2)
kg = Ep(Ep(w)) - pi2(w) - m**2*w
extra = expand((m*r3 - kg)[0])
assert expand(extra - (q*hb*B[2]*w[0] + (Ep(pi_(2, w)) - pi_(2, Ep(w)))[0])) == 0
# --- added after review: a Galilean first-order system with g = 0
chis = [f(2, 'h%d_' % i) for i in range(3)]
w1 = Ep(chi) + sum((pi_(i, chis[i]) for i in range(3)), zeros(2, 1))
w2_ = [pi_(i, chi) + 2*m*chis[i] for i in range(3)]
sol = [-pi_(i, chi)/(2*m) for i in range(3)]
el = Ep(chi) + sum((pi_(i, sol[i]) for i in range(3)), zeros(2, 1))
assert zero(el - (Ep(chi) - pi2(chi)/(2*m)))            # no sigma.B term: g = 0
cb = [chis[i] + v[i]*chi/2 for i in range(3)]
for i in range(3):
    assert zero(pi_(i, chi) - m*v[i]*chi + 2*m*cb[i] - w2_[i])
b1 = (Ep(chi) - vp(chi) + m*v2/2*chi
      + sum((pi_(i, cb[i]) - m*v[i]*cb[i] for i in range(3)), zeros(2, 1)))
assert zero(b1 - (w1 - sum((v[i]*w2_[i]/2 for i in range(3)), zeros(2, 1))))
# a copy spin j = 1 combined to total spin 1/2 gives g = -2/3
J_, S_, j_ = Rational(1, 2), Rational(1, 2), 1
gJ = 2*(J_*(J_+1) + S_*(S_+1) - j_*(j_+1))/(2*J_*(J_+1))
assert gJ == -Rational(2, 3)
print('PASS F04')
