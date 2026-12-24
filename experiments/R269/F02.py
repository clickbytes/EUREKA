"""R269 F02: sources and self-interaction. Exact symbolic checks."""
import sympy as sp
from common import *

al, be, lam = sp.symbols("alpha beta lambda", positive=True)
w, k = sp.symbols("omega k", real=True)
kd = sp.Matrix(sp.symbols("k0:4"))
ku = eta * kd
k2 = (ku.T * kd)[0]

# Maxwell operator on A_mu: identically transverse. The beta term is not.
E = al * (-k2 * eta + ku * ku.T)           # E^{mu nu} A_nu
assert sp.expand(kd.T * E) == sp.zeros(1, 4)
Eb = E - be * ku * ku.T
assert sp.expand(kd.T * Eb) == sp.expand(-be * k2 * ku.T) and sp.expand(kd.T * Eb) != sp.zeros(1, 4)
# with beta != 0 an exchange between non-conserved sources has a double pole
z = sp.symbols("z")
J1, J2, kJ1, kJ2 = sp.symbols("J1J2 J2sq kJ1 kJ2")
exch = (J1 - kJ1 * kJ2 / z) / (al * z) + kJ1 * kJ2 / z / (be * z)
assert sp.denom(sp.together(exch)).as_poly(z).degree() == 2
assert sp.simplify(exch.subs(be, al) - J1 / (al * z)) == 0
assert sp.simplify(exch.subs(kJ1, 0) - J1 / (al * z)) == 0

# One vector field, V = lambda (A^2)^3: X = a^2 - phi^2.
asq, phi = sp.symbols("asq phi", real=True)
X = asq - phi**2
V = lambda Y: lam * Y**3
Vp = sp.diff(V(z), z).subs(z, X)
# H_can = pi^2/2 + B^2/2 + phi div(pi) + V, with constraint div(pi) = 2 phi V'
rho = 2 * phi * Vp
Hpot = sp.factor(V(X) + phi * rho)
assert sp.expand(Hpot - lam * X**2 * (asq + 5 * phi**2)) == 0
assert sp.diff(V(X) + phi * sp.Symbol("rho"), phi) == sp.Symbol("rho") - rho
# zero datum has three solutions when asq>0: the constraint does not fix phi
s = sp.symbols("s", positive=True)
assert set(sp.solve(rho.subs(asq, s), phi)) == {0, sp.sqrt(s), -sp.sqrt(s)}
# the same for every massless potential: V'(0)=0 gives f(0)=f(+-a)=0
# no identity: V changes under A -> A + d(lambda)
a0, a1, d0, d1 = sp.symbols("A0 A1 d0 d1", real=True)
assert sp.expand((-(a0 + d0)**2 + (a1 + d1)**2)**3 - (-a0**2 + a1**2)**3) != 0
# negative control: the massless potential of even power has energy of either sign
Heven = sp.factor((X**2) + phi * 2 * phi * 2 * X)
assert Heven.subs({asq: 1, phi: 2}) < 0 < Heven.subs({asq: 2, phi: 0})

# Short longitudinal waves dA = d(chi) on a constant background: cone of d^2V/dA dA.
Au = sp.symbols("a0:4", real=True)
Av = sp.Matrix(Au)                               # A_mu
Y = (Av.T * eta * Av)[0]
hess = sp.hessian(lam * Y**3, Au)                # d^2V / dA_mu dA_nu
disp = sp.factor((kd.T * hess * kd)[0])
bg = {Au[0]: 0, Au[1]: 1, Au[2]: 0, Au[3]: 0}
along = sp.factor(disp.subs(bg).subs({kd[0]: -w, kd[1]: k, kd[2]: 0, kd[3]: 0}))
assert set(sp.solve(along, w)) == {sp.sqrt(5) * k, -sp.sqrt(5) * k}
across = sp.factor(disp.subs(bg).subs({kd[0]: -w, kd[1]: 0, kd[2]: k, kd[3]: 0}))
assert set(sp.solve(across, w)) == {k, -k}
assert hess.subs({x: 0 for x in Au}) == sp.zeros(4, 4)

# A nonlinear field admits non-conserved sources: take A = f(x) dx, J := its field equation.
xs, f0 = sp.symbols("x f0", real=True)
f = sp.exp(-xs**2)
J_x = 6 * lam * (f**2)**2 * f            # F = 0 here, so J = dV/dA
assert sp.diff(J_x, xs) != 0

# Constant mode count: dependence of the constraint on phi, 2V' - 4 phi^2 V'', must vanish for all data.
v1, v2 = sp.symbols("Vp Vpp")                    # V'(X), V''(X) at fixed X, phi free
cond = sp.Poly(2 * v1 - 4 * phi**2 * v2, phi)
assert sp.solve(cond.coeffs(), [v1, v2]) == {v1: 0, v2: 0}
ex = 3 * X**2
assert sp.expand(2 * ex - 4 * phi**2 * 6 * X - sp.diff(2 * phi * ex, phi)) == 0
assert sp.expand(sp.diff(2 * phi * ex, phi)) != 0

# Every analytic massless potential V' = c X^n is superluminal near the vacuum, either sign of c.
cc = sp.symbols("cc", real=True, nonzero=True)
om2, kx, kp, ax_ = sp.symbols("om2 kx kp ax", positive=True)
Xs = sp.symbols("Xs", positive=True)
for n in (1, 2, 3, 4):
    Vp_, Vpp_ = cc * Xs**n, sp.diff(cc * Xs**n, Xs)
    cone = Vp_ * (-om2 + kx**2 + kp**2) + 2 * Vpp_ * (ax_ * kx)**2
    root = sp.solve(cone.subs(Xs, ax_**2), om2)
    assert len(root) == 1 and sp.expand(root[0] - ((1 + 2 * n) * kx**2 + kp**2)) == 0

# Spin 2: what the identity leaves of the source condition.
# Diff: div E = 0.  TDiff (kappa != 0): div E is a gradient.
a_, kap, nu = sp.symbols("a kappa nu")
full = [sym(i, j) for i in range(4) for j in range(i, 4)]
form = lambda e: tensor_form(e, w, k, a=a_, b=-2 * a_, c=2 * a_, d=-a_ + kap, mu1=0, mu2=nu)
M = hermitian_matrix(full, form)
h = sp.Matrix(sp.symbols("h0:10"))
rows = M * h
idx = [(i, j) for i in range(4) for j in range(i, 4)]
Eq = sp.zeros(4, 4)                              # E^{mu nu}
for n, (i, j) in enumerate(idx):
    Eq[i, j] = Eq[j, i] = rows[n] / (1 if i == j else 2)
div = (k_low(w, k).T * Eq).applyfunc(sp.expand)
grad = (eta * k_low(w, k))                       # k^nu
ratio = sp.cancel(div[0] / grad[0])
assert all(sp.cancel(div[i] - ratio * grad[i]) == 0 for i in range(4))
assert ratio.subs({kap: 0, nu: 0}) == 0 and ratio.subs({kap: 1, nu: 0}) != 0 and ratio.subs({kap: 0, nu: 1}) != 0
print("PASS R269 F02: sources and self-interaction")
