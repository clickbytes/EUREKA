"""R233/F05 exact checks: replacements for the action."""
import itertools
import sympy as sp

K, A, B, beta = sp.symbols('K A B beta')
u, w, n1, n2 = sp.symbols('u w n1 n2')
v, n = [u, w], [n1, n2]
gam = 1/sp.sqrt(1 - K*(u**2 + w**2))
D = lambda F: sum(-n[i]*F.diff(v[i]) + K*sum(n[j]*v[j] for j in range(2))*v[i]*F.diff(v[i])
                  for i in range(2))
E = A*gam - B
mu = -beta*A
p = [mu*gam*u, mu*gam*w]
alpha = K/beta
assert sp.simplify(D(E) - alpha*sum(n[i]*p[i] for i in range(2))) == 0
for j in range(2):
    assert sp.simplify(D(p[j]) - n[j]*(beta*E + beta*B)) == 0
# wrong normalisation is rejected
assert sp.simplify(D(E) - 2*alpha*sum(n[i]*p[i] for i in range(2))) != 0

# radial equations used in the derivation
r = sp.symbols('r', positive=True)
q = sp.Function('q')
F = q(sp.sqrt(u**2 + w**2))*u
rr = sp.sqrt(u**2 + w**2)
s = sp.symbols('s')
dq = q(s).diff(s).subs(s, rr)
want = -n1*q(rr) - (n1*u + n2*w)*u*(dq/rr - K*(rr*dq + q(rr)))
assert sp.simplify((D(F).doit() - want).subs({u: sp.Rational(3, 5)*r, w: sp.Rational(4, 5)*r}).doit()) == 0
g1 = 1/sp.sqrt(1 - K*r**2)
assert sp.simplify(g1.diff(r)*(1 - K*r**2) - K*r*g1) == 0
# work relation fixes mu = K A
mm = sp.symbols('mu')
assert sp.solve(sp.simplify((A*g1).diff(r) - r*(mm*g1*r).diff(r)), mm) == [A*K]
assert sp.simplify((A*g1).diff(r) - r*(2*K*A*g1*r).diff(r)) != 0
# exchange network countermodel keeps WRK
M = sp.symbols('M', positive=True)
assert (M*r**2/2).diff(r) == r*(M*r).diff(r)

# FR04: wave system without constant multiplier
T, Z, mu2 = sp.symbols('T Z mu2')          # symbols of d/dt, d/dz
box = T**2 - Z**2
O = sp.Matrix([[box, T], [0, box + mu2]])
m = sp.symbols('m1:5')
MM = sp.Matrix(2, 2, m)
defect = (MM*O - (MM*O).subs(T, -T).subs(Z, -Z).T).expand()
eqs = []
for entry in defect:
    eqs += sp.Poly(entry, T, Z, mu2).coeffs()
sol = sp.solve(eqs, m, dict=True)
assert all(sp.simplify(MM.subs(so).det()) == 0 for so in sol)
t, z, k, om = sp.symbols('t z k omega')
yf = sp.Function('y')(t, z)
xf = sp.Function('x')(t, z)
W = lambda f: f.diff(t, 2) - f.diff(z, 2)
X = xf - yf.diff(t)/mu2
on_x = -yf.diff(t)                 # W x
on_y = -mu2*yf                     # W y
assert sp.simplify(on_x - on_y.diff(t)/mu2) == 0
# the massive-mode solution: x = -i omega y0 / mu^2 and X = 0
ph = sp.exp(sp.I*(k*z - om*t))
ym = ph
xm = -sp.I*om*ph/mu2
onshell = {om: sp.sqrt(k**2 + mu2)}
assert sp.simplify((W(xm) + ym.diff(t)).subs(onshell)) == 0
assert sp.simplify((xm - ym.diff(t)/mu2)) == 0
# Sigma density of a wave field is conserved on solutions
f1, f2 = sp.Function('X1')(t, z), sp.Function('X2')(t, z)
dens = f1*f2.diff(t) - f2*f1.diff(t)
flux = f1*f2.diff(z) - f2*f1.diff(z)
assert sp.expand(dens.diff(t) - flux.diff(z) - (f1*W(f2) - f2*W(f1))) == 0
# LIN countermodel keeping SYM and GEN: |phi|^4 plane waves, amplitude r, c = 1
rv, a0, V0, gc, kv, muv = sp.symbols('r a V g k mu', positive=True)
w4 = sp.sqrt(kv**2 + muv**2 + 2*gc*rv**2)
E4 = a0*V0*rv**2*(w4**2 + kv**2 + muv**2 + gc*rv**2)
J4 = 2*a0*V0*w4*rv**2
assert sp.simplify(E4.diff(rv) - w4*J4.diff(rv)) == 0          # GEN
assert sp.simplify(E4 - J4*w4 + a0*gc*V0*rv**4) == 0            # E != J omega
# one mode, any invariant Omega = f(r) r dr ^ dtheta: dJ = f r dr, dE = omega dJ
# definitional check of E = J omega from Sigma (holds by construction)
S, wsym = sp.symbols('S omega')    # S = Sigma(u, ubar), Sigma(u,u)=0 by invariance
En = -((-sp.I*wsym)*0 + (sp.I*wsym)*S + (-sp.I*wsym)*(-S))/2
J = -sp.I*S
assert sp.expand(En - wsym*J) == 0
assert sp.expand(wsym**2*En - wsym*J) != 0

# FR09: tensor multiplier, symbol level
eta = sp.diag(-1, 1, 1, 1)
al, be, lam = sp.symbols('alpha beta lambda')
kk = sp.symbols('k0:4')
kup = eta*sp.Matrix(kk)
k2 = sum(kk[i]*kup[i] for i in range(4))
pairs = list(itertools.combinations_with_replacement(range(4), 2))


def basis(p_):
    h = sp.zeros(4)
    h[p_[0], p_[1]] = h[p_[1], p_[0]] = 1
    return h


def op(h, lm):
    tr = sum(eta[i, i]*h[i, i] for i in range(4))
    kh = [sum(kup[a_]*h[a_, nu] for a_ in range(4)) for nu in range(4)]
    kkh = sum(kup[i]*kh[i] for i in range(4))
    Ee = sp.Matrix(4, 4, lambda i, j: al*(k2*h[i, j] - kk[i]*kh[j] - kk[j]*kh[i])
                   + be*kk[i]*kk[j]*tr - be*eta[i, j]*k2*tr + al*eta[i, j]*kkh)
    trE = sum(eta[i, i]*Ee[i, i] for i in range(4))
    return Ee + lm*eta*trE


def form(lm):
    out = [op(basis(p_), lm) for p_ in pairs]
    return sp.Matrix(10, 10, lambda a_, b_: sum(
        (eta*basis(pairs[a_])*eta)[i, j]*out[b_][i, j] for i in range(4) for j in range(4)))


good = form((be - al)/(2*al))
assert (good - good.T).applyfunc(sp.cancel) == sp.zeros(10)
bad = form(0)
assert (bad - bad.T).applyfunc(sp.factor) != sp.zeros(10)
assert (bad - bad.T).subs(be, al).expand() == sp.zeros(10)
# B part is still solved: M invertible iff 1+4 lambda != 0
assert sp.solve(1 + 4*(be - al)/(2*al), be) == [al/2]

# FR06: covariant vector operator is self-adjoint
a_, b_, c_ = sp.symbols('a b c')
Ov = sp.Matrix(4, 4, lambda i, j: (a_*k2 + c_)*int(i == j) + b_*kup[i]*kk[j])
low = eta*Ov
assert (low - low.T).expand() == sp.zeros(4)
print('PASS R233/F05')
