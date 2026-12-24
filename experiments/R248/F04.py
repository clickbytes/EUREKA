"""R248/F04: exits from the first-order law, one linear mode each."""
from sympy import I, Matrix, Poly, Rational as R, diff, expand, simplify, solve, sqrt, symbols, Function, limit, oo

lam, k = symbols("lambda k")
tau, V, w, eta, nu, K, c = symbols("tau V w eta nu K c", real=True)
g = 1 / sqrt(1 - V**2)
# rest frame: w tau v_tt + w v_t = eta v_xx; boost: d_t' = g(d_t + V d_x), d_x' = g(d_x + V d_t)
Dt, Dx = g * (lam + I * k * V), g * (I * k + V * lam)
disp = expand(w * tau * Dt**2 + w * Dt - eta * Dx**2)
# Landau (tau = 0): runaway root in a moving fluid
land = simplify(disp.subs({tau: 0, k: 0}))
roots = solve(land, lam)
grow = w * sqrt(1 - V**2) / (eta * V**2)
assert any(simplify(r - grow) == 0 for r in roots) and grow.subs({w: 1, eta: 1, V: R(1, 2)}) > 0
assert all(r == 0 or r.free_symbols for r in roots)
assert simplify(disp.subs({tau: 0, V: 0}) - (w * lam + eta * k**2)) == 0  # control: stable at rest
# Eckart (tau = -kappa T / w): runaway already at rest
kap, T = symbols("kappa T", positive=True)
eck = disp.subs({V: 0, k: 0, tau: -kap * T / w})
assert any(simplify(r - w / (kap * T)) == 0 for r in solve(eck, lam))
# general tau: Hurwitz test for the complex quadratic s^2 + (p1 + i q1) s + (p2 + i q2)
A = tau * w - eta * V**2
quad = Poly(expand(disp / g**2), lam).all_coeffs()
assert simplify(quad[0] - A) == 0
p1, q1 = w * sqrt(1 - V**2) / A, 2 * k * V * (tau * w - eta) / A
p2, q2 = k**2 * (eta - tau * w * V**2) / A, k * V * w * sqrt(1 - V**2) / A
assert simplify(quad[1] / quad[0] - (p1 + I * q1)) == 0
assert simplify(quad[2] / quad[0] - (p2 + I * q2)) == 0
crit = p1**2 * p2 + p1 * q1 * q2 - q2**2
assert simplify(crit - w**2 * eta * k**2 * (1 - V**2) ** 3 / A**3) == 0
# tau >= eta / w gives A >= eta (1 - V^2) > 0; below it some |V| < 1 has A < 0
assert expand((A - eta * (1 - V**2)).subs(tau, eta / w)) == 0
assert A.subs({w: 1, eta: 1, tau: R(1, 2), V: R(9, 10)}) < 0
# general frame (Kovtun eq. 4.3) is this equation with tau = theta / w
th, om, kx, v0 = symbols("theta omega k_x v0")
g0 = 1 / sqrt(1 - v0**2)
F = (th - v0**2 * eta) * om**2 + (I * w / g0 - 2 * (th - eta) * kx * v0) * om - I * w * kx * v0 / g0 \
    - k**0 * eta * kx**2 + (kx * v0) ** 2 * th
mine = disp.subs({tau: th / w, lam: -I * om, V: v0, k: kx})
assert simplify(expand(mine * (1 - v0**2) + F)) == 0

# Maxwell memory: finite front speed, stable
tm = symbols("t_m", positive=True)
n_ = symbols("n", positive=True)
r = solve(tm * lam**2 + lam + n_ * k**2, lam)
assert all(simplify(abs(limit(x_ / (I * k), k, oo)) - sqrt(n_ / tm)) == 0 for x_ in r)
# Korteweg capillarity (second derivatives): lam^2 + nu k^2 lam + c^2 k^2 + K k^4, rho0 = 1
M = Matrix([[lam, I * k], [I * k * (c**2 + K * k**2), lam + nu * k**2]])
assert expand(M.det() - (lam**2 + nu * k**2 * lam + c**2 * k**2 + K * k**4)) == 0
# power law tau = -2 m |s|^(n-1) s
s = symbols("s", positive=True)
m = symbols("m", positive=True)
for n in (R(1, 2), 3):
    t_ = 2 * m * s**n
    assert (t_ * s).is_positive
assert limit(2 * m * s ** R(1, 2) / s, s, 0) == oo and limit(2 * m * s**3 / s, s, 0) == 0
# cubic term keeps positive production but is not linear
a_, b_ = symbols("a b", positive=True)
assert expand((a_ + b_ * s**2) * s * 2) != expand(2 * a_ * s)
print("PASS F04")
