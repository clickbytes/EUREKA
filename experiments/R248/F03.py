"""R248/F03: entropy production, and what well-posedness and stability give."""
from sympy import I, Matrix, Poly, symbols, sqrt, solve, zeros, Function, diff, Integer as Z, Rational as R
from common import *

G = gradU()
th = div(U)
om = diff(U[1], x) - diff(U[0], y)
sig = (G + G.T) / 2 - th / 2 * I2
eta, zeta, etaH, xi = symbols("eta zeta eta_H xi")
kap, chi, kapH, chiH = [Function(n)(rho, T) for n in ("kappa", "chi", "kappaH", "chiH")]
tauH = -etaH * (eps * sig + (eps * sig).T)
tau = -2 * eta * sig - zeta * th * I2 + tauH - xi * om * I2
q = -kap * grad(T) - chi * grad(rho) - kapH * eps * grad(T) - chiH * eps * grad(rho)
a, b = Function("a")(rho, T), Function("b")(rho, T)
extra = a * eps * grad(rho) + b * eps * grad(T)
prod = -contract(tau, G) / T + q.dot(grad(1 / T)) + div(extra)
assert zero(contract(tauH, G))  # odd viscosity produces nothing
aux = (a.diff(T) - b.diff(rho))  # coefficient of grad rho x grad T in div(extra)
want = (2 * eta * contract(sig, sig) + zeta * th**2 + xi * om * th) / T \
    + kap * grad(T).dot(grad(T)) / T**2 + chi * grad(rho).dot(grad(T)) / T**2 \
    + chiH * grad(T).dot(eps * grad(rho)) / T**2 \
    + aux * grad(T).dot(eps * grad(rho))
assert zero((prod - want).doit())
assert not zero((prod - want + 2 * aux * grad(T).dot(eps * grad(rho))).doit())  # control
# the current can cancel chi_H: aux = a_T - b_rho = -chi_H / T^2 is solved by b = int chi_H / T^2 drho

# three dimensions: q = c(T) curl u is compensated by the entropy current h(T) curl u
z = symbols("z")
Y = (x, y, z)
r3, T3 = Function("rho")(*Y), Function("T")(*Y)
u3 = [Function(f"u{i}")(*Y) for i in range(3)]
w = Matrix([diff(u3[2], y) - diff(u3[1], z), diff(u3[0], z) - diff(u3[2], x), diff(u3[1], x) - diff(u3[0], y)])
g3 = lambda f: Matrix([diff(f, s) for s in Y])
c = Function("c")
s = symbols("s")
from sympy import Integral
h = Integral(c(s) / s**2, (s, 1, T3))
cur = sum(diff(h * w[i], Y[i]) for i in range(3))
assert zero((c(T3) * w.dot(g3(1 / T3)) + cur).doit())
cr = Function("c")(r3, T3)  # control: rho dependence is not compensated by the same current
assert not zero((cr * w.dot(g3(1 / T3)) + cur).doit())

# odd and vorticity terms in the linear momentum equation
lap = lambda f: diff(f, x, 2) + diff(f, y, 2)
f = -divT(tauH)
assert all(zero(e) for e in f - etaH * (eps * U).applyfunc(lap))
assert all(zero(e) for e in -divT(-xi * om * I2) - xi * grad(om))

# longitudinal stability with general thermodynamic coefficients
lam, k, nu, K, C, A, gb = symbols("lambda k nu K C A gb", real=True)
# (C lam + K k^2)(lam^2 + nu k^2 lam + A k^2) + gb lam k^2
p = Poly((C * lam + K * k**2) * (lam**2 + nu * k**2 * lam + A * k**2) + gb * lam * k**2, lam)
a3, a2, a1, a0 = p.all_coeffs()
H = expand(a2 * a1 - a3 * a0)
assert zero(H - ((C * nu + K) * K * nu * k**6 + (C * nu * (C * A + gb) + K * gb) * k**4))
# the same polynomial from the linear equations: mass, momentum, energy
rho0, T0, bb = symbols("rho0 T0 b", positive=True)
M = Matrix([[lam, I * k * rho0, 0], [I * k * A / rho0, lam + nu * k**2, I * k * bb], [0, I * k * T0 * rho0 * bb, C * lam + K * k**2]])
assert zero(M.det() - p.as_expr().subs(gb, T0 * rho0 * bb**2))


def stable(coeffs):
    b3, b2, b1, b0 = coeffs
    if b3 < 0:
        b3, b2, b1, b0 = -b3, -b2, -b1, -b0
    return b3 > 0 and b2 > 0 and b1 > 0 and b0 > 0 and b2 * b1 > b3 * b0


def at(vals, kk):
    return [co.subs(vals).subs(k, kk) for co in (a3, a2, a1, a0)]


ks = [R(1, 100), R(1, 3), 1, 7, 1000]
# zeta < 0: eta = 1, zeta = -1/2 in d = 3 gives nu_L = 4/3 - 1/2 = 5/6
neg = {nu: R(5, 6), K: 1, C: R(3, 2), A: 1, gb: 1}
assert all(stable(at(neg, kk)) for kk in ks)
assert all(v > 0 for v in (a3.subs(neg), expand(H.subs(neg) / k**4).subs(k, 0)))
assert not stable(at({**neg, K: -1}, 1)) and not stable(at({**neg, nu: -R(1, 6)}, 1000))  # controls
# negative heat capacity with negative conductivity is stable
bad = {nu: 1, K: -1, C: -1, A: 2, gb: 1}
flip = [-co.subs(bad) for co in (a3, a2, a1, a0)]
assert zero(flip[1] * flip[2] - flip[0] * flip[3] - 2 * k**6)
assert all(stable(at(bad, kk)) for kk in ks)

# chi != 0: ideal gas rho0 = T0 = R = 1, cv = 3/2, chi = 1/2, kappa = nu = 1
X_ = symbols("chi")
Mc = Matrix([[lam, I * k, 0], [I * k, lam + nu * k**2, I * k], [X_ * k**2, I * k, R(3, 2) * lam + K * k**2]])
pc = Poly(expand(Mc.det()), lam)
c3, c2, c1, c0 = pc.all_coeffs()
assert zero(c0 - (K - X_) * k**4) and zero(c3 - R(3, 2)) and zero(c2 - (K + 3 * nu / 2) * k**2)
assert zero(c1 - (R(5, 2) * k**2 + K * nu * k**4))
hur = expand((c2 * c1 - c3 * c0).subs({K: 1, nu: 1, X_: R(1, 2)}))
assert all(v > 0 for v in Poly(hur, k).coeffs())
assert all(stable([co.subs({K: 1, nu: 1, X_: R(1, 2)}).subs(k, kk) for co in (c3, c2, c1, c0)]) for kk in ks)

# two dimensions, odd viscosity, barotropic: stability of rest and short waves
aa, b_, hh, c2s, x_ = symbols("a b h c2 x")
Mo = Matrix([[lam, I * k, 0], [I * k * c2s, lam + aa * k**2, (x_ - hh) * k**2], [0, hh * k**2, lam + b_ * k**2]])
po = Poly(expand(Mo.det()), lam)
assert zero(po.all_coeffs()[0] - 1) and zero(po.all_coeffs()[3] - c2s * b_ * k**4)
assert zero(po.all_coeffs()[2] - ((aa * b_ + hh * (hh - x_)) * k**4 + c2s * k**2))
assert zero(po.all_coeffs()[1] - (aa + b_) * k**2)
# eta < 0 with odd viscosity: viscous block decays (well posed), density mode grows at a bounded rate
w_ = {aa: 1, b_: -R(1, 10), hh: 1, x_: 0, c2s: 1}
block = Matrix([[w_[aa], -w_[hh]], [w_[hh], w_[b_]]])
assert block.trace() > 0 and block.det() > 0
big = po.as_expr().subs(w_)
assert big.subs({lam: 0, k: 100}) < 0 and big.subs({lam: 1, k: 100}) > 0  # a real root in (0, 1)
assert simplify(-w_[c2s] * w_[b_] / block.det()) == R(1, 9)
# xi != 0 keeps stability for all k but makes the production indefinite
xs = {aa: 1, b_: 1, hh: 0, x_: 5, c2s: 1}
for kk in ks:
    co = Poly(po.as_expr().subs(xs).subs(k, kk), lam).all_coeffs()
    assert stable(co)
s_, th_, om_ = symbols("sigma theta omega")
assert (2 * th_**2 + 5 * om_ * th_).subs({th_: 1, om_: -1}) < 0

# time reversal t -> -t, u -> -u: material acceleration even, viscous force odd
force = -divT(-2 * eta * sig)
rev = force.subs({U[0]: -U[0], U[1]: -U[1]}, simultaneous=True).doit()
assert all(zero(e) for e in rev + force) and not all(zero(e) for e in force)
# longitudinal cubic with chi != 0: chi enters the constant term only
r0, A_, b0, g0_, chs = symbols("rho0 A b g chi")
Mg = Matrix([[lam, I * k * r0, 0], [I * k * A_ / r0, lam + nu * k**2, I * k * b0],
             [chs * k**2, I * k * g0_, C * lam + K * k**2]])
q3, q2, q1, q0 = Poly(expand(Mg.det()), lam).all_coeffs()
assert zero(q3 - C) and zero(q2 - (C * nu + K) * k**2)
assert zero(q1 - (K * nu * k**4 + (C * A_ + g0_ * b0) * k**2))
assert zero(q0 - (K * A_ - r0 * b0 * chs) * k**4)
# every sign case with K < 0 or nu < 0 has a negative q2 or a negative large-k q1 (C = 1)
for Kv in (-2, -1, 0, 1, 2):
    for nv in (-2, -1, 0, 1, 2):
        if Kv < 0 or nv < 0:
            assert nv + Kv < 0 or Kv * nv < 0
# ideal gas with chi = kappa T/(2 rho): stable at every rest state
T0s = symbols("T0", positive=True)
r0s, Ks, ns, ks_ = symbols("r K n k", positive=True)
Mi = Matrix([[lam, I * ks_ * r0s, 0], [I * ks_ * T0s / r0s, lam + ns * ks_**2, I * ks_],
             [Ks * T0s / (2 * r0s) * ks_**2, I * ks_ * T0s * r0s, R(3, 2) * r0s * lam + Ks * ks_**2]])
m3, m2, m1, m0 = Poly(expand(Mi.det()), lam).all_coeffs()
assert zero(m0 - Ks * T0s * ks_**4 / 2)
assert all(co.is_positive for co in Poly(expand(m2 * m1 - m3 * m0), ks_).coeffs())
# control: constant chi = 1/2 is unstable at rho0 = 3, T0 = 1
assert q0.subs({K: 1, A_: 1, r0: 3, b0: 1, chs: R(1, 2), k: 1}) < 0
print("PASS F03")
