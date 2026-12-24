"""Independent checks for the R248 review. Exact; does not import the author's code."""
from itertools import product

from sympy import Function, I, Matrix, Poly, Rational as R, diff, expand, eye, simplify, sqrt, symbols

t, x, y = symbols("t x y")
X = (x, y)
fn = lambda n: Function(n)(t, x, y)
rho = fn("rho")
u = Matrix([fn("ux"), fn("uy")])
V = Matrix(symbols("V1 V2"))
eps = Matrix([[0, 1], [-1, 0]])
I2 = eye(2)
zero = lambda e: simplify(expand(e)) == 0
allzero = lambda M: all(zero(e) for e in M)
grad = lambda f: Matrix([diff(f, a) for a in X])
divT = lambda M: Matrix([diff(M[i, 0], x) + diff(M[i, 1], y) for i in range(2)])
G = Matrix(2, 2, lambda i, j: diff(u[i], X[j]))
th = G.trace()
om = G[1, 0] - G[0, 1]

# 1. Mass flux J = rho u, momentum density g = J + h. Tensor boost of Pi gives P' = P - h V^T.
h = Matrix([fn("h1"), fn("h2")])
P = Matrix(2, 2, lambda i, j: fn(f"P{i}{j}"))
J = rho * u
g = J + h
Pi = rho * u * u.T + P
Pib = Pi - g * V.T - V * J.T + rho * V * V.T
Pb = Pib - rho * (u - V) * (u - V).T
assert allzero(Pb - P + h * V.T)  # frame independent P <=> h = 0
assert (h * V.T)[0, 1] != (h * V.T)[1, 0]

# 1b. The author's mass-diffusion flux has a P = Pi - rho u u that depends on u itself.
D = symbols("D")
r = grad(rho)
Pmodel = -D * (u * r.T + r * u.T - u.dot(r) * I2)
shift = Pmodel.subs({u[0]: u[0] - V[0], u[1]: u[1] - V[1]}, simultaneous=True).doit() - Pmodel
assert not allzero(shift) and allzero(divT((r * V.T - V.dot(r) * I2)))  # only div-free, not zero

# 2. Momentum balance with a mass source R is not boost invariant.
Rm = fn("R")
mom = lambda rh, v, Pm, dt: dt(rh * v) + divT(rh * v * v.T + Pm)
boost_dt = lambda A: A.diff(t) + V[0] * A.diff(x) + V[1] * A.diff(y)
diffm = mom(rho, u - V, P, boost_dt) - mom(rho, u, P, lambda A: A.diff(t))
mass = rho.diff(t) + diff(J[0], x) + diff(J[1], y)
assert allzero(diffm + V * mass)  # with mass = R the residual is -V R

# 2b. Energy conservation in every frame implies momentum and mass conservation.
E = fn("E")
Q = Matrix([fn("Qx"), fn("Qy")])
Pg = Matrix(2, 2, lambda i, j: fn(f"Pi{i}{j}"))
gg = Matrix([fn("g1"), fn("g2")])
Jg = Matrix([fn("J1"), fn("J2")])
V2 = V.dot(V)
Eb = E - V.dot(gg) + rho * V2 / 2
Qb = Q - E * V - Pg.T * V + V * V.dot(gg) + V2 / 2 * Jg - rho * V2 / 2 * V
dv = lambda F: diff(F[0], x) + diff(F[1], y)
res = boost_dt(Eb) + dv(Qb)
en = E.diff(t) + dv(Q)
mo = gg.diff(t) + divT(Pg)
ma = rho.diff(t) + dv(Jg)
assert zero(res - (en - V.dot(mo) + V2 / 2 * ma))

# 3. The antisymmetric-stress countermodel: couple stress and a symmetric flux with the same force.
er = symbols("eta_r")
tau = er * om * eps
m = 2 * er * Matrix([u[1], -u[0]])
assert zero(dv(m) - (tau[0, 1] - tau[1, 0]))  # angular momentum x*g is still locally conserved
Ptau = -er * (G - G.T)
assert allzero(Ptau - tau)
C = -2 * er * (G.T - th * I2)
assert allzero(divT(C))
Ps = Ptau + C
assert allzero(Ps - Ps.T) and allzero(divT(Ps) - divT(tau))
S = (G + G.T) / 2
sig = S - th / 2 * I2
assert allzero(Ps - (-2 * er * sig - (-er) * th * I2))  # eta = eta_r, zeta = -eta_r in d = 2

# 4. Longitudinal cubic with chi != 0: chi enters only the constant term.
lam, k, nu, K, C_, A, b, chi, r0, T0 = symbols("lambda k nu K C A b chi rho0 T0")
M = Matrix([[lam, I * k * r0, 0], [I * k * A / r0, lam + nu * k**2, I * k * b],
            [chi * k**2, I * k * T0 * r0 * b, C_ * lam + K * k**2]])
a3, a2, a1, a0 = Poly(expand(M.det()), lam).all_coeffs()
assert zero(a3 - C_) and zero(a2 - (C_ * nu + K) * k**2)
assert zero(a1 - (K * nu * k**4 + (C_ * A + T0 * r0 * b**2) * k**2))
assert zero(a0 - (A * K - r0 * b * chi) * k**4)
# K < 0 with A K - r0 b chi > 0 has a positive constant term: the K<0 step needs a2, a1 instead.
assert a0.subs({A: 1, K: -1, r0: 1, b: 1, chi: -2, k: 1}) > 0
for Kv, nv in product((-1, 0, 1), (-1, 0, 1)):
    if Kv >= 0 and nv >= 0:
        continue
    vals = {K: Kv, nu: nv, C_: 1, A: 1, b: 1, r0: 1, T0: 1, k: 100}
    assert a2.subs(vals) < 0 or a1.subs(vals) < 0
# Ideal gas p = rho T: chi = kappa/2 fails at rho0 = 3, T0 = 1; chi = kappa T/(2 rho) does not.
gas = {K: 1, A: 1, b: 1, r0: 3, T0: 1, k: 1}
assert a0.subs({**gas, chi: R(1, 2)}) < 0 and a0.subs({**gas, chi: R(1, 6)}) > 0

# 5. theta*omega is not a divergence: its Euler-Lagrange expression is non-zero.
L = th * om
el = [sum(diff(L.diff(diff(u[i], a)), a) for a in X) for i in range(2)]
assert not all(zero(e) for e in el)

# 6. Counts from SO(2) charges. O(2) keeps one of each mirror pair (charge 0: mirror-even only).
def count(out, inp, mirrors):
    pairs = [(p, q) for p in out for q in inp if p[0] == q[0]]
    if not mirrors:
        return len(pairs)
    zero_q = sum(1 for p, q in pairs if p[0] == 0 and p[1] == q[1])
    return zero_q + sum(1 for p, q in pairs if p[0] != 0) // 2


pm = lambda n, mult: [(n, 1)] * mult + [(-n, 1)] * mult  # (charge, mirror parity)
sym2 = [(0, 1)] + pm(2, 1)
grad2 = [(0, 1), (0, -1)] + pm(2, 1)
assert (count(sym2, grad2, False), count(sym2, grad2, True)) == (4, 2)
sym3 = [(0, 1), (0, 1)] + pm(1, 1) + pm(2, 1)
grad3 = [(0, 1), (0, 1), (0, -1)] + pm(1, 2) + pm(2, 1)
assert (count(sym3, grad3, False), count(sym3, grad3, True)) == (12, 7)
only_Lz = [(0, 1), (0, 1)] + pm(1, 2) + pm(2, 1)  # only Pi_xy = Pi_yx
assert count(only_Lz, grad3, False) == 16

# 7. Relativistic shear: the k = 0 moving-frame root, both sides of tau = eta/w.
w, eta, tau_ = 1, 1, R(1, 2)
v = R(4, 5)
gam = 1 / sqrt(1 - v**2)
s = -w / (gam * (w * tau_ - eta * v**2))
assert s > 0 and -w / (gam * (w * 1 - eta * v**2)) < 0

# 8. Quoted ratio.
assert R(14, 49) == R(2, 7)
# Second round.
# 9. W = Pi - g u^T is boost invariant for any h = g - J, so momentum balance alone does not force h = 0.
g1 = rho * u + h
W = Matrix(2, 2, lambda i, j: fn(f"W{i}{j}"))
Pi1 = W + g1 * u.T
g1b = g1 - rho * V
Pi1b = Pi1 - g1 * V.T - V * (rho * u).T + rho * V * V.T
assert allzero(Pi1b - g1b * (u - V).T - W)
assert allzero(Pi1 - Pi1.T - (h * u.T - u * h.T) - (W - W.T))  # symmetry then forces h = 0

# 10. Sign proof without the Gibbs relation: the energy-equation coupling gg is free.
gg_ = symbols("gg")
M2 = Matrix([[lam, I * k * r0, 0], [I * k * A / r0, lam + nu * k**2, I * k * b],
             [chi * k**2, I * k * gg_, C_ * lam + K * k**2]])
c3, c2, c1, c0 = Poly(expand(M2.det()), lam).all_coeffs()
assert not c2.has(chi, A, gg_, b) and zero(c1 - K * nu * k**4 - (C_ * A + gg_ * b) * k**2)
assert not c2.has(r0) and zero(c0 - (A * K - r0 * b * chi) * k**4)

# 11. Counts with only Pi_xy = Pi_yx, and strain rate only.
strain = [(0, 1), (0, 1)] + pm(1, 1) + pm(2, 1)
assert (count(only_Lz, grad3, True), count(only_Lz, strain, False), count(only_Lz, strain, True)) == (9, 10, 7)

# 12. A power law with n = 1/2 has no Newtonian limit at small gradients.
z = symbols("z", positive=True)
assert (z ** R(1, 2) / z).limit(z, 0) == float("inf")
print("PASS R248 review")
