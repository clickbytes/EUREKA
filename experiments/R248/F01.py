"""R248/F01: balance identities, stress symmetry, and two countermodels."""
from common import *

V = Matrix(symbols("V1 V2"))
P = Matrix(2, 2, lambda i, j: Function(f"P{i}{j}")(t, x, y))
J = rho * U
# boost covariance of the momentum flux: Pi' = Pi - g V - V J + rho V V leaves Pi - rho u u fixed
Pi = rho * U * U.T + P
Pip = Pi - J * V.T - V * J.T + rho * V * V.T
assert all(zero(e) for e in Pip - rho * (U - V) * (U - V).T - P)
assert not all(zero(e) for e in Pi - rho * (U - V) * (U - V).T - P)  # control

# angular momentum: d/dt(x g_y - y g_x) + div(x Pi_y. - y Pi_x.) = Pi_yx - Pi_xy when dg/dt=-div Pi
Q = Matrix(2, 2, lambda i, j: Function(f"Q{i}{j}")(t, x, y))
gdot = -divT(Q)
lhs = x * gdot[1] - y * gdot[0] + div(Matrix([x * Q[1, j] - y * Q[0, j] for j in range(2)]))
assert zero(lhs - (Q[1, 0] - Q[0, 1]))

# AMC countermodel: tau_anti = eta_r * omega * eps
er = symbols("eta_r", positive=True)
om = diff(U[1], x) - diff(U[0], y)
tau = er * om * eps
assert zero(-contract(tau, gradU()) - er * om**2)  # entropy production T*sigma >= 0
assert not zero(tau[1, 0] - tau[0, 1])  # torque
psi = Function("psi")(t, x, y)
ui = Matrix([diff(psi, y), -diff(psi, x)])
omi = diff(ui[1], x) - diff(ui[0], y)
lap = lambda f: diff(f, x, 2) + diff(f, y, 2)
assert all(zero(e) for e in -divT(er * omi * eps) - er * ui.applyfunc(lap))

# MFM countermodel: mass flux J = rho u - D grad rho, momentum density g = rho u
D = symbols("D", positive=True)


def S(a):
    g = grad(rho)
    return a * g.T + g * a.T - a.dot(g) * I2


assert all(zero(e) for e in divT(S(V)) - V * lap(rho))
Jm = J - D * grad(rho)
PiM = rho * U * U.T - D * S(U) + P
# boosted flux must equal Pi - g V - V J + rho V V up to a divergence-free tensor
boosted = PiM.subs({U[0]: U[0] - V[0], U[1]: U[1] - V[1]}, simultaneous=True).doit()
target = PiM - J * V.T - V * Jm.T + rho * V * V.T
assert all(zero(e) for e in divT(boosted - target))
assert not all(zero(e) for e in divT((rho * (U - V) * (U - V).T + P) - target))  # control
# internal-energy source left over from total energy conservation
th = div(U)
G = gradU()
v = G * U - U * th
tr2 = sum(G[i, j] * G[j, i] for i in range(2) for j in range(2))
assert zero(grad(rho).dot(v) - (div(rho * v) - rho * (tr2 - th**2)))
Ps = Matrix([[P[0, 0], P[0, 1]], [P[0, 1], P[1, 1]]])
PiS = rho * U * U.T - D * S(U) + Ps
eint_source = contract(Ps, G) + D * rho * (tr2 - th**2)
e = Function("e")(t, x, y)  # internal energy per mass
Ps = Matrix([[P[0, 0], P[0, 1]], [P[0, 1], P[1, 1]]])
PiS = rho * U * U.T - D * S(U) + Ps
rdot = -div(Jm)
gd = -divT(PiS)
work = contract(Ps, G) + D * rho * (tr2 - th**2)
ree_dot = -div(e * Jm) - work  # d(rho e)/dt with q = 0
kin_dot = U.dot(gd) - U.dot(U) / 2 * rdot
E = rho * U.dot(U) / 2 + rho * e
flux = E * Jm / rho + Ps * U + D * rho * v
assert zero(ree_dot + kin_dot + div(flux))  # total energy is conserved with a local flux
assert not zero(ree_dot + D * rho * (tr2 - th**2) + kin_dot + div(flux))  # control

# entropy balance for the ideal gas p = rho T, e = cv T (R = 1)
cv, eta, zeta, kap = symbols("cv eta zeta kappa", positive=True)
sig = (G + G.T) / 2 - th / 2 * I2
tau = -2 * eta * sig - zeta * th * I2
Pg = rho * T * I2 + tau
q = -kap * grad(T)
Tdot = (-div(cv * T * Jm + q) - contract(Pg, G) - D * rho * (tr2 - th**2) - cv * T * rdot) / (rho * cv)
from sympy import log
s = cv * log(T) - log(rho)
sdot = cv / T * Tdot - rdot / rho
prod = rdot * s + rho * sdot + div(s * Jm + q / T + D * grad(rho))
om = diff(U[1], x) - diff(U[0], y)
want = ((2 * eta - D * rho) * contract(sig, sig) + (zeta + D * rho / 2) * th**2 + D * rho * om**2 / 2) / T
want += kap * grad(T).dot(grad(T)) / T**2 + D * grad(rho).dot(grad(rho)) / rho
assert zero(prod - want)
assert not zero(prod - want - D * rho * om**2 / T)  # control
# redefinition g~ = J: the stress becomes P - D rho (div u_J) at first order in D
uJ = U - D * grad(rho) / rho
thJ = div(uJ)
diffP = PiS - D * div(Jm) * I2 - rho * uJ * uJ.T - Ps + D * rho * thJ * I2
rest = diffP.applyfunc(lambda f: simplify(expand(f.doit())))
# what remains is quadratic in D, hence second order in gradients
assert all(zero(f - f.coeff(D, 2) * D**2) for f in rest)
assert not all(zero(f) for f in rest)
# energy balance in a boosted frame = energy - V.momentum + V^2/2 mass
E_ = Function("E")(t, x, y)
Q_ = Matrix([Function("Qx")(t, x, y), Function("Qy")(t, x, y)])
gg = Matrix([Function("gx")(t, x, y), Function("gy")(t, x, y)])
Jg = Matrix([Function("Jx")(t, x, y), Function("Jy")(t, x, y)])
Pg_ = Matrix(2, 2, lambda i, j: Function(f"Pi{i}{j}")(t, x, y))
V2 = V.dot(V)
boost_dt = lambda A: A.diff(t) + V[0] * A.diff(x) + V[1] * A.diff(y)
Eb = E_ - V.dot(gg) + rho * V2 / 2
Qb = Q_ - E_ * V - Pg_.T * V + V * V.dot(gg) + V2 / 2 * (Jg - rho * V)
en = E_.diff(t) + div(Q_)
mo = gg.diff(t) + divT(Pg_)
ma = rho.diff(t) + div(Jg)
assert zero(boost_dt(Eb) + div(Qb) - (en - V.dot(mo) + V2 / 2 * ma))
assert not zero(boost_dt(Eb) + div(Qb) - en)  # control

# g = rho u + h with frame-independent h and P: the boosted momentum balance leaves (V.grad) h
h = Matrix([Function("hx")(t, x, y), Function("hy")(t, x, y)])
bal = lambda v, dt: dt(rho * v + h) + divT(rho * v * v.T + P)
mass = rho.diff(t) + div(rho * U)
res = bal(U - V, boost_dt) - bal(U, lambda A: A.diff(t))
want = V[0] * h.diff(x) + V[1] * h.diff(y) - V * mass
assert all(zero(e) for e in res - want)
assert not all(zero(e) for e in res + V * mass)  # control: h not uniform

# AMC countermodel: divergence-free C symmetrizes it; a couple stress also balances it
G_ = gradU()
C_ = -2 * er * (G_.T - div(U) * I2)
assert all(zero(e) for e in divT(C_))
tau_a = er * (diff(U[1], x) - diff(U[0], y)) * eps
assert all(zero(e) for e in (tau_a + C_) - (tau_a + C_).T)
mcs = 2 * er * Matrix([U[1], -U[0]])
assert zero(div(mcs) - (tau_a[0, 1] - tau_a[1, 0]))
print("PASS F01")
