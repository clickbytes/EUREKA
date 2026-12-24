"""R269 F01: free spin-1 and spin-2 fields. Exact symbolic checks."""
import sympy as sp
from common import *

al, be, ga, z, lam, kap, nu = sp.symbols("alpha beta gamma z lambda kappa nu", real=True)

# ---- Spin 1 ----
# L = -alpha/4 F^2 - beta/2 (dA)^2 - gamma/2 A^2 equals -1/2 A*(P1 theta + P0 omega)A.
kd = sp.Matrix(sp.symbols("k0:4"))
ku = eta * kd
k2 = (ku.T * kd)[0]
A = sp.Matrix(sp.symbols("A0:4"))
Ac = sp.Matrix(sp.symbols("B0:4"))
Au, Acu = eta * A, eta * Ac
FF = 2 * (k2 * (Acu.T * A)[0] - (ku.T * Ac)[0] * (ku.T * A)[0])
L = -al / 4 * FF - be / 2 * (ku.T * Ac)[0] * (ku.T * A)[0] - ga / 2 * (Acu.T * A)[0]
long = (ku.T * Ac)[0] * (ku.T * A)[0] / k2
trans = (Acu.T * A)[0] - long
P1, P0 = al * k2 + ga, be * k2 + ga
assert sp.cancel(L + (P1 * trans + P0 * long) / 2) == 0
assert sp.cancel(L + (P1 * trans + (P0 + 1) * long) / 2) != 0  # negative control
# a,b form: a dA.dA + b (div A)^2 is Maxwell-like exactly when a+b = 0 (alpha=-2a, beta=-2(a+b)).
qa, qb = sp.symbols("a_v b_v")
Lab = qa * k2 * (Acu.T * A)[0] + qb * (ku.T * Ac)[0] * (ku.T * A)[0]
assert sp.expand(Lab - L.subs({al: -2 * qa, be: -2 * (qa + qb), ga: 0})) == 0
# gauge invariance of the action iff P0 = 0
shift = {A[i]: A[i] + sp.I * kd[i] * lam for i in range(4)}
dL = sp.expand(L.subs(shift, simultaneous=True) - L)
assert sp.simplify(dL.subs({be: 0, ga: 0})) == 0
assert sp.simplify(dL.subs({be: 1, ga: 0})) != 0
assert sp.simplify(dL.subs({be: 0, ga: 1})) != 0

# Longitudinal sector at wave number q, homogeneous in the transverse directions:
# A0 = -phi, A_z = i u (phi, u real amplitudes of cos / sin modes).
q = sp.symbols("q", positive=True)
phi, u, dphi, du = sp.symbols("phi u dphi du", real=True)
Ez = -du - q * phi
div = dphi - q * u
LL = al / 2 * Ez**2 - be / 2 * div**2 + ga / 2 * (phi**2 - u**2)
H = sp.expand(dphi * sp.diff(LL, dphi) + du * sp.diff(LL, du) - LL)
# beta>0: large velocity of phi; beta<0: large phi (gamma>0), large u (gamma<0), linear in phi (gamma=0)
assert H.subs({phi: 0, u: 0, du: 0}).coeff(dphi, 2) == -be / 2
ref = H.subs({dphi: 0, du: 0, u: 0})
assert ref.coeff(phi, 2) == -al * q**2 / 2 - ga / 2
ref2 = H.subs({phi: 0, du: 0, dphi: q * u})   # pi_phi = 0
assert sp.expand(ref2 - (ga / 2) * u**2) == 0
# gamma = 0, beta<0: with pi_u fixed, H is linear in phi
pu = sp.diff(LL, du)
dus = sp.solve(sp.Symbol("p") - pu, du)[0]
Hc = sp.expand(H.subs(du, dus).subs({ga: 0, dphi: q * u, u: 0}))
assert Hc.coeff(phi, 1) != 0 and Hc.coeff(phi, 2) == 0
# negative control: beta=0, gamma=0 is a perfect square
assert sp.simplify(H.subs({be: 0, ga: 0}) - al / 2 * (du**2 - q**2 * phi**2)) == 0

# Residues of 1/P add to zero when deg P >= 2 with simple real roots: both signs occur.
for roots in [(0, 1), (0, 2, 5), (1, 3, 4, 9)]:
    P = sp.prod([z + r for r in roots])
    res = [1 / sp.diff(P, z).subs(z, -r) for r in roots]
    assert sum(res) == 0 and any(x > 0 for x in res) and any(x < 0 for x in res)
# massless local action with P0 != 0: z divides P0, so omega/P0 = k k/(z P0) has order >= 2 at z=0
for P0t in [3 * z, z**2, z * (z + 4)]:
    assert sp.fraction(sp.cancel(1 / (z * P0t)))[1].as_poly(z).EC() != 0
    assert sp.roots(sp.denom(sp.cancel(1 / (z * P0t))), z)[0] >= 2

# P0 != 0 without a double pole (e.g. -1/2 dA.dA, P0 = P1 = z): the residue is eta/R0 + c k k.
R0, cc, k0 = sp.symbols("R0 cc k0", real=True)
kn0 = k0 * sp.Matrix([1, 0, 0, 1])
res = eta / R0 + cc * (eta * kn0) * (eta * kn0).T
tl, tv = sp.Matrix([1, 0, 0, 0]), sp.Matrix([0, 1, 0, 0])
assert (tv.T * res * tv)[0] == 1 / R0 and (tl.T * res * tl)[0].subs(k0, 0) == -1 / R0
# massive local form: P0 linear and healthy needs P0(0) < 0, spin 1 healthy needs P0(0) = P1(0) > 0
m1, m0, A1, B0 = sp.symbols("m1 m0 A1 B0", positive=True)
assert (A1 * (z + m1)).subs(z, 0) > 0 and (-B0 * (z + m0)).subs(z, 0) < 0

# Little group: a null rotation shifts a helicity polarization by a multiple of k.
s = sp.symbols("s", real=True)
N = sp.Matrix([[0, 1, 0, 0], [1, 0, 0, -1], [0, 0, 0, 0], [0, 1, 0, 0]])  # generator, contravariant
R = sp.eye(4) + s * N + s**2 * N**2 / 2
assert N**3 == sp.zeros(4, 4) and sp.expand(R.T * eta * R - eta) == sp.zeros(4, 4)
kn = sp.Matrix([1, 0, 0, 1])
eps = sp.Matrix([0, 1, sp.I, 0])
assert R * kn == kn and sp.expand(R * eps - eps - s * kn) == sp.zeros(4, 1)

# ---- Spin 2 ----
# Rest frame (homogeneous fields): sectors decouple.
q2 = sym(1, 2)                      # spin 2
v = sym(0, 1)                       # spin 1
n_, t_ = sym(0, 0), sp.diag(0, 1, 1, 1) / 3   # spin 0: n = h00, t = trace of h_ij
form0 = lambda e: tensor_form(e, w, 0)
M2 = hermitian_matrix([q2], form0)[0]
assert sp.expand(M2 - 2 * (-a * w**2 - mu1 / 2)) == 0
M1 = hermitian_matrix([v], form0)[0]
assert sp.expand(M1 - ((2 * a + b) * w**2 + mu1)) == 0
# L(velocities) = K qdot^2/2 - ...: helicity 2 healthy needs a<0; spin 1 has H = (2a+b) vdot^2 - mu1 v^2.
S = hermitian_matrix([n_, t_], lambda e: tensor_form(e, w, 0, b=-2 * a))


def kin(M):
    return M.applyfunc(lambda x: sp.expand(x).coeff(w, 2))


# Every (c,d): det of the spin-0 kinetic matrix is -(2a/3) kappa with one formula for kappa.
kappa = d + a / 2 - c / 2 + 3 * c**2 / (8 * a)
K = kin(S)
assert sp.simplify(K.det() + sp.Rational(2, 3) * a * kappa) == 0
assert sp.simplify(K.det() + sp.Rational(2, 3) * a * (d + a)) != 0      # control
# kappa > 0 (a<0): det K > 0 and K[n,n] < 0 : both negative. kappa<0: det<0, indefinite.
num = {a: -1, c: 0}
for dv, det_sign, knn_sign in [(sp.Integer(1), 1, -1), (sp.Integer(-1), -1, None)]:
    Kn = K.subs(num).subs(d, dv)
    assert sp.sign(Kn.det()) == det_sign
    if knn_sign:
        assert sp.sign(Kn[0, 0]) == knn_sign
# field redefinition h -> h + l eta h keeps a, b and rescales kappa by a square
l = sp.symbols("l", real=True)
e = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f"e{min(i,j)}{max(i,j)}"))
tr = sum(eta[i, i] * e[i, i] for i in range(4))
left = tensor_form(e + l * eta * tr, w, k, b=-2 * a)
c2 = (1 + 4 * l) * c - 4 * l * a
d2 = d * (1 + 4 * l)**2 + a * (2 * l + 4 * l**2) - 2 * a * l**2 + c * l * (1 + 4 * l)
right = tensor_form(e, w, k, b=-2 * a, c=c2, d=d2, mu1=mu1,
                    mu2=mu2 * (1 + 4 * l)**2 + mu1 * (2 * l + 4 * l**2))
assert sp.expand(left - right) == 0
kap2 = kappa.subs({c: c2, d: d2}, simultaneous=True)
assert sp.simplify(kap2 - (1 + 4 * l)**2 * kappa) == 0

# Massive, kappa=0, Diff kinetic term (c=2a, d=-a): only mu2 = -mu1 removes the ghost.
F = S.subs({c: 2 * a, d: -a})
assert F[0, 0].free_symbols == {mu1, mu2} and sp.expand(kin(F)[1, 1]) != 0
assert sp.simplify(kin(F)[1, 1] - 2 * a / 3) == 0      # L = (2a/3) tdot^2 < 0
assert sp.expand(F[0, 0].subs(mu2, -mu1)) == 0 and F[0, 1].subs(mu2, -mu1) != 0
# Weyl kinetic term (c=a, d=-3a/8): the null direction r=(n,t)=(1,-3)
W = S.subs({c: a, d: -3 * a / 8})
r = sp.Matrix([1, -3])
assert sp.simplify(kin(W) * r) == sp.zeros(2, 1)
assert sp.simplify(kin(W) - a / 24 * sp.Matrix([[9, 3], [3, 1]])) == sp.zeros(2, 2)
mass = W.subs(w, 0)
rr = sp.expand((r.T * mass * r)[0])
rs = mass * r
assert sp.solve(rr, mu2) == [-mu1 / 4]
assert sp.simplify(rs.subs(mu2, -mu1 / 4)) == sp.zeros(2, 1)   # r drops out, no constraint
# the remaining variable s=3n+t then has negative kinetic energy
s_vec = sp.Matrix([0, 1])
assert sp.simplify((s_vec.T * kin(W) * s_vec)[0].subs(a, -1)) < 0

# Massless helicity 1 at wave number k: h01 = v, h31 = i u.
B1 = [sym(0, 1), sym(3, 1) * sp.I]
H1 = hermitian_matrix(B1, lambda e: tensor_form(e, w, k, mu1=0))
vv, uu, dv_, du_ = sp.symbols("v u dv du", real=True)
Lh1 = (2 * a + b) * dv_**2 - 2 * b * k * dv_ * uu + b * k**2 * uu**2 - 2 * a * du_**2 \
    - 2 * a * k**2 * vv**2 + 2 * a * k**2 * uu**2
# same form in momentum space: d/dt -> -i omega
x = sp.Matrix(sp.symbols("x0:2"))
cx = x.conjugate()
ql = ((2 * a + b) * w**2 * cx[0] * x[0] + b * k * ((sp.I * w * cx[0]) * x[1] + (-sp.I * w * x[0]) * cx[1])
      + b * k**2 * cx[1] * x[1] - 2 * a * w**2 * cx[1] * x[1]
      - 2 * a * k**2 * cx[0] * x[0] + 2 * a * k**2 * cx[1] * x[1])
assert sp.expand((cx.T * H1 * x)[0] - ql) == 0
Ham = sp.expand(dv_ * sp.diff(Lh1, dv_) + du_ * sp.diff(Lh1, du_) - Lh1)
assert sp.expand(Ham - ((2 * a + b) * dv_**2 - 2 * a * du_**2 + 2 * a * k**2 * vv**2 - (b + 2 * a) * k**2 * uu**2)) == 0
assert Ham.subs({b: -2 * a, vv: 0, uu: 0, du_: 0}) == 0

# K[n,n] for every c,d.
assert sp.simplify(K[0, 0] - (-kappa + 3 * (2 * a - c)**2 / (8 * a))) == 0

# Relativity witnesses: two wave speeds, positive energy, no gradient shift survives.
cT, cL, lam2 = sp.symbols("cT cL lam2", positive=True)
q3 = sp.Matrix([0, 0, k])
aa = sp.Matrix(sp.symbols("ax ay az"))
U = lambda v: (cT**2 * q3.cross(v).dot(q3.cross(v)) + cL**2 * q3.dot(v)**2) / 2
assert sp.expand(U(aa + q3 * lam2) - U(aa)) != 0
assert sp.expand(U(q3) - cL**2 * k**4 / 2) == 0

# Invariances. xi_mu plane wave: delta e = k xi + xi k.
kd2 = k_low(w, k)
xi = sp.Matrix(sp.symbols("xi0:4", real=True))
phiW = sp.symbols("phiW", real=True)
gauge = sp.I * (kd2 * xi.T + xi * kd2.T)
div_xi = (eta * kd2).dot(xi)
tdiff = {xi[0]: sp.solve(div_xi, xi[0])[0]}
full = [sym(i, j) for i in range(4) for j in range(i, 4)]


def eom(extra, **kw):
    """True iff extra is a null direction of the quadratic form."""
    M = hermitian_matrix(full, lambda e: tensor_form(e, w, k, **kw))
    coord = sp.Matrix([extra[i, j] for i in range(4) for j in range(i, 4)])
    return all(sp.cancel(sp.expand(y)) == 0 for y in M * coord)


assert eom(gauge, a=a, b=-2 * a, c=2 * a, d=-a, mu1=0, mu2=0)                 # Diff
assert eom(gauge.subs(tdiff), b=-2 * a, mu1=0)                                # TDiff, any c,d,mu2
assert not eom(gauge, a=a, b=-2 * a, c=2 * a, d=-a, mu1=0, mu2=mu2)               # h^2 breaks Diff
assert eom(eta * phiW, a=a, b=-2 * a, c=a, d=-3 * a / 8, mu1=0, mu2=0)        # Weyl
assert not eom(eta * phiW, a=a, b=-2 * a, c=2 * a, d=-a, mu1=0, mu2=0)
assert not eom(gauge.subs(tdiff), b=0, mu1=0)                                     # control

# Energy of the trace mode in the TDiff theory: averaged H = (omega/2) e^* dM/domega e.
kap_, m2 = sp.symbols("kap m2", real=True)
x3 = sp.symbols("x3", real=True)
pure = sp.I * (kd2 * sp.Matrix([0, 0, 0, x3]).T + sp.Matrix([0, 0, 0, x3]) * kd2.T)   # xi = x3 dz
coord = sp.Matrix([pure[i, j] for i in range(4) for j in range(i, 4)])
M = hermitian_matrix(full, lambda e: tensor_form(e, w, k, a=a, b=-2 * a, c=2 * a, d=-a + kap_, mu1=0, mu2=nu))
val = sp.expand((coord.conjugate().T * M * coord)[0])
sig2 = 4 * k**2 * x3**2                                          # |trace|^2
assert sp.expand(val - sig2 * (kap_ * (k**2 - w**2) - nu / 2)) == 0
on = {w: sp.sqrt(k**2 - nu / (2 * kap_))}
Havg = sp.expand(w / 2 * (coord.conjugate().T * M.diff(w) * coord)[0])
assert sp.expand(Havg + kap_ * w**2 * sig2) == 0                 # positive iff kappa<0
# Harmonic-gauge action (ALLS model): b=0 is not TDiff invariant.
harm = dict(a=a, b=0, c=0, d=-a / 2, mu1=0, mu2=0)
assert not eom(gauge.subs(tdiff), **harm)
print("PASS R269 F01: spin-1 and spin-2 free actions")
