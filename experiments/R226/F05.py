"""F05: Noether identity, Coulomb countermodels, duality, flux readings, numbers."""
import itertools
import sympy as sp
from common import ETA, X, check, zero, field

r = range(4)
al, ga = sp.symbols("alpha gamma")
A = [sp.Function(f"A{m}")(*X) for m in r]
Fdn = [[sp.diff(A[n], X[m]) - sp.diff(A[m], X[n]) for n in r] for m in r]
Fup = [[ETA[m, m] * ETA[n, n] * Fdn[m][n] for n in r] for m in r]
Aup = [ETA[m, m] * A[m] for m in r]
lhs = [al * sum(sp.diff(Fup[m][n], X[m]) for m in r) - ga * Aup[n] for n in r]  # = -J^n
divJ = -sum(sp.diff(lhs[n], X[n]) for n in r)
check(zero(divJ - ga * sum(sp.diff(Aup[n], X[n]) for n in r)), "div J = gamma div A")

# Coulomb countermodel: vector + scalar with s = kappa q.
kap, q, Q, m, v, rr = sp.symbols("kappa q Q m v r", positive=True)
E = Q / (4 * sp.pi * rr ** 2)
phi = kap * Q / (4 * sp.pi * rr)
gradphi = sp.diff(phi, rr)
check(zero(gradphi + kap * E), "grad phi")
gam = 1 / sp.sqrt(1 - v ** 2)
# dp/dt = q E + q kappa grad(phi)/gamma, p=(m - q kappa phi) gamma v
F = q * E + q * kap * gradphi / gam
check(zero(F.subs(v, 0) - (1 - kap ** 2) * q * E), "static Coulomb")
Fmax = (1 - kap ** 2) * q * E  # Maxwell with the same static constant
diff = sp.simplify((F - Fmax).subs({v: sp.Rational(3, 5), kap: sp.Rational(1, 2)}))
check(diff != 0, "moving test charge separates")

# Duality rotation of charges and fields.
th = sp.symbols("theta")
E3 = sp.Matrix(sp.symbols("e1:4"))
B3 = sp.Matrix(sp.symbols("b1:4"))
V = sp.Matrix(sp.symbols("v1:4"))
qe, qm, n = sp.symbols("q_e q_m n")


def force(qe_, qm_, E_, B_):
    return qe_ * (E_ + V.cross(B_)) + qm_ * (B_ - V.cross(E_))


c, s = sp.cos(th), sp.sin(th)
rot = force(c * qe + s * qm, -s * qe + c * qm, c * E3 + s * B3, -s * E3 + c * B3)
check((rot - force(qe, qm, E3, B3)).applyfunc(sp.trigsimp) == sp.zeros(3, 1), "duality")
u = ((E3.dot(E3) + B3.dot(B3)) / 2)
ur = ((c * E3 + s * B3).dot(c * E3 + s * B3) + (-s * E3 + c * B3).dot(-s * E3 + c * B3)) / 2
check(sp.trigsimp(sp.expand(u - ur)) == 0, "energy invariant")
# A common ratio q_m/q_e=n rotates away; unequal ratios leave a magnetic charge.
t0 = sp.atan(n)
check(sp.simplify(-sp.sin(t0) * qe + sp.cos(t0) * n * qe) == 0, "common ratio removed")
check(sp.simplify((-sp.sin(t0) * qe + sp.cos(t0) * 2 * n * qe).subs({n: 1, qe: 1})) != 0, "unequal stays")

# Readings of charge invariance: source moving along x with speed u, resting probe.
t, x, y, z = X
uu = sp.Symbol("u", real=True)
Qs = sp.Symbol("Q")
g2 = 1 / (1 - uu ** 2)
Rs = sp.sqrt(g2 * (x - uu * t) ** 2 + y ** 2 + z ** 2)
pos = sp.Matrix([x - uu * t, y, z])
Em = Qs * sp.sqrt(g2) * pos / (4 * sp.pi * Rs ** 3)
Bm = sp.Matrix([uu, 0, 0]).cross(Em)


def curl(V_):
    return sp.Matrix([sp.diff(V_[2], y) - sp.diff(V_[1], z), sp.diff(V_[0], z) - sp.diff(V_[2], x),
                      sp.diff(V_[1], x) - sp.diff(V_[0], y)])


def divg(V_):
    return sp.diff(V_[0], x) + sp.diff(V_[1], y) + sp.diff(V_[2], z)


at = {t: 0, x: sp.Rational(1, 3), y: sp.Rational(2, 5), z: sp.Rational(1, 7), uu: sp.Rational(3, 5), Qs: 1}
cB = curl(Bm)
check(all(abs(sp.N(e_.subs(at), 30)) < sp.Float("1e-25") for e_ in (cB - Em.diff(t))), "curl B = dE/dt")
check(sp.simplify(divg(Bm)) == 0 and sp.simplify(divg(cB)) == 0, "both extra terms have no flux density")
check(any(sp.N(e_.subs(at)) != 0 for e_ in Bm) and any(sp.N(e_.subs(at)) != 0 for e_ in cB), "nonzero for moving source")
check(Bm.subs(uu, 0) == sp.zeros(3, 1) and curl(Bm.subs(uu, 0)) == sp.zeros(3, 1), "Coulomb at mutual rest")
# Scalar witness: flux of the resting-probe force through a sphere depends on u.
aa = sp.sqrt(1 - uu ** 2)
Qeff = 1 - sp.Rational(1, 4) * aa * sp.atanh(uu) / uu  # kappa=1/2, Q=1
check(abs(sp.N(Qeff.subs(uu, sp.Rational(1, 10 ** 6))) - sp.Rational(3, 4)) < 1e-11, "static value")
check(abs(sp.N(Qeff.subs(uu, sp.Rational(3, 5))) - sp.Rational(3, 4)) > 1e-3, "flux charge not invariant")

# ModMax index across a magnetic field, from the cone speed, and the Compton length.
tau, gam_ = sp.symbols("tau gamma", positive=True)
n2 = ((1 + tau) / (1 - tau)).subs(tau, sp.tanh(gam_))
check(sp.simplify((n2 - sp.exp(2 * gam_)).rewrite(sp.exp)) == 0, "n=e^gamma")
hbarc_eVm = sp.Rational("197.3269804") * sp.Rational(1, 10 ** 9)
length = hbarc_eVm / sp.Rational(1, 10 ** 18)
check(1.97e11 < float(length) < 1.98e11, "Compton length")
print("F05 ok")
