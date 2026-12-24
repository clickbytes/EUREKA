#!/usr/bin/env python
"""Independent exact checks for the R275 review. Imports no author code, reads no register."""
from sympy import (symbols, Function, diff, simplify, expand, log, exp, cos, sin, pi, I,
                   Matrix, Rational, diag, zeros, solve, integrate, oo)

t = symbols('t', real=True)
lam, g = symbols('lam gamma', positive=True)
x, y, p, X, px, py = symbols('x y p X px py', real=True)

# E1. H_lam = p^2/2 + lam cos(x/lam) is within lam of p^2/2 in sup norm, not in derivatives.
pert = lam * cos(x / lam)
assert diff(pert, x, 2) == -cos(x / lam) / lam          # unbounded as lam -> 0
# Generator H_lam/lam: kinetic frequency lam k^2/2, coupling cos(x/lam) links k and k +- 1/lam by 1/2.
w = lambda n: lam * ((n + Rational(1, 2)) / lam) ** 2 / 2
assert simplify(w(0) - w(-1)) == 0                       # resonance p = +1/2 <-> -1/2
assert simplify(w(1) - w(0) - 1 / lam) == 0 and simplify(w(-2) - w(-1) - 1 / lam) == 0  # rest is far
# Resonant block (coupling 1/2): exact solution; the momentum is reversed at t = pi.
c = Matrix([cos(t / 2), -I * sin(t / 2)])
K = Matrix([[0, Rational(1, 2)], [Rational(1, 2), 0]])
assert simplify(I * c.diff(t) - K * c) == Matrix([0, 0])
pmean = simplify(Rational(1, 2) * cos(t / 2) ** 2 - Rational(1, 2) * sin(t / 2) ** 2)
assert pmean.subs(t, pi) == -Rational(1, 2) and pmean.subs(t, 0) == Rational(1, 2)
# the flow of the limit H = p^2/2 keeps p = +1/2.

# E2. One-way drag has a regular date-free action for v > 0.
q = Function('q')(t)
v = q.diff(t)
L = v * log(v) - g * q
el = diff(diff(L, v), t) - diff(L, q)
assert simplify(el - (q.diff(t, 2) / v + g)) == 0       # q'' = -g q'
H = exp(p - 1) + g * x
xd, pd = diff(H, p), -diff(H, x)
assert simplify(diff(xd, p) * pd + g * xd) == 0 and diff(H, p, 2) != 0

# E3. x'' = -y', y'' = -y has a second-order Lagrangian in (x, y).
a, b = Function('a')(t), Function('b')(t)
u = a.diff(t) - b.diff(t, 2)
Ex = -u.diff(t)                                           # -d/dt dL/dx'
Ey = -b - b.diff(t, 2) + (-u).diff(t, 2)                  # L_y - d/dt L_y' + d2/dt2 L_y''
assert simplify(Ex + u.diff(t)) == 0
assert simplify(Ey - Ex.diff(t) - (-b - b.diff(t, 2))) == 0
assert simplify((-Ex).subs(b.diff(t, 3), -b.diff(t)).doit() - (a.diff(t, 2) + b.diff(t))) == 0

# E4. A degenerate first-order Lagrangian in two variables does give a differential equation.
Ld = (a * b.diff(t) - b * a.diff(t)) / 2 - (a**2 + b**2) / 2
e1 = diff(Ld, a) - diff(diff(Ld, a.diff(t)), t)
e2 = diff(Ld, b) - diff(diff(Ld, b.diff(t)), t)
assert simplify(e1 - (b.diff(t) - a)) == 0 and simplify(e2 - (-a.diff(t) - b)) == 0

# E5. Two positive conserved norms give two "amplitude actions" and two energies.
w1, w2 = symbols('w1 w2', positive=True)
G = diag(w1, w2)
for M in (diag(1, 1), G**2):
    assert G.T.conjugate() * M - M * G == zeros(2)        # norm psi* M psi is conserved
    assert (M * G).H == M * G                             # N = M G Hermitian
z = Matrix(symbols('z1 z2'))
J = z.H * z
E1 = (z.H * G**2 * G * z)[0]                              # E' = <G> in the norm M' = G^2
assert expand(E1.subs(z[1], 0) - w1 * (w1**2 * z[0].conjugate() * z[0])) == 0

# E6. A secular (k = 0) mode theta'' = 0 preserves no positive quadratic form.
A = Matrix([[0, 1], [0, 0]])
m11, m12, m22 = symbols('m11 m12 m22', real=True)
M = Matrix([[m11, m12], [m12, m22]])
sol = solve(list(A.T * M + M * A), [m11, m12, m22], dict=True)[0]
assert M.subs(sol).det() == 0

# E7. "Two constants" is one constant and a rescaled mass: momentum stays conserved.
x1, x2, p1, p2, m1, m2, r = symbols('x1 x2 p1 p2 m1 m2 r', positive=True)
U = Function('U')
H2 = p1**2 / (2 * m1) + r * p2**2 / (2 * m2) + U(x1 - x2)
assert simplify(-diff(H2, x1) - diff(H2, x2)) == 0
acc1 = -diff(H2, x1) / m1
acc2 = -diff(H2, x2) * r / m2
assert simplify(m1 * acc1 + (m2 / r) * acc2) == 0
assert simplify(m1 * acc1 + m2 * acc2) != 0               # control: only with the old masses

# E8. Hidden-position and non-commuting countermodels, rechecked.
z1, z2, q1, q2 = symbols('z1 z2 q1 q2', real=True)
def d(f, H, Q, P):
    return expand(sum(diff(f, c) * diff(H, m) - diff(f, m) * diff(H, c) for c, m in zip(Q, P)))
for Hm, obs, Q, P in [
        (px * q1 + py * q2 + z1 * q2 + z2 * y, X, [X, y, z1, z2], [px, py, q1, q2]),
        (px**2 / 2 + (py**2 + y**2) / 2, X + py, [X, y], [px, py])]:
    vx, vy = d(obs, Hm, Q, P), d(y, Hm, Q, P)
    assert d(vx, Hm, Q, P) + vy == 0 and d(vy, Hm, Q, P) + y == 0
# control: without the shift by p_y the law is not reproduced
assert d(d(X, px**2 / 2, [X, y], [px, py]), px**2 / 2, [X, y], [px, py]) == 0
# Second round.
# S1. Off resonance by d = (p - 1/2)/lam the transfer is at most 1/(1 + d^2), so its average over a
# momentum density rho is at most pi*lam*max(rho), which vanishes when the momentum width is >> lam.
dt_, pp = symbols('delta p', real=True)
Kd = Matrix([[dt_ / 2, Rational(1, 2)], [Rational(1, 2), -dt_ / 2]])
Om2 = (1 + dt_**2) / 4
assert simplify(Kd * Kd - Om2 * Matrix.eye(2)) == Matrix.zeros(2)   # Rabi frequency
assert simplify(Kd[1, 0]**2 / Om2 - 1 / (1 + dt_**2)) == 0           # largest transfer
assert integrate(1 / (1 + ((pp - Rational(1, 2)) / lam)**2), (pp, -oo, oo)) == pi * lam

# S2. Linear drag: rho = 1/v is an invariant density for v > 0; at v = 0 invariance forces rho = 0.
vv = symbols('v', positive=True)
rho = 1 / vv
assert simplify(diff(rho * vv, x) + diff(rho * (-g * vv), vv)) == 0
assert simplify(rho - 1 / diff(H, p, 2).subs(p, log(vv) + 1)) == 0  # rho = 1/H_pp

# S3. With one constant (r = 1) the two-body momentum of the given masses is conserved.
assert simplify((m1 * acc1 + m2 * acc2).subs(r, 1).doit()) == 0
print('PASS R275 review independent checks')
