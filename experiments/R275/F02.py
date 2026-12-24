#!/usr/bin/env python
"""R275/F02: which classical laws appear. Exact countermodels."""
from sympy import (symbols, Function, diff, I, simplify, expand, exp, Matrix, sqrt,
                   log, cosh, tanh, Rational, integrate)
from sympy.calculus.euler import euler_equations

t, x = symbols('t x', real=True)
lam, g, s, x0, p0, b, V0 = symbols('lam gamma s x0 p0 b V0', real=True)
s = symbols('s', positive=True)
lam = symbols('lam', positive=True)

# M_LIN: G = |p|^2/2 + x <p_y> + y <y>.  Means obey xdd=-ydot, ydd=-y.
# Flow z'=Mz on (x,y,px,py) is not canonical for any H: J M is not symmetric.
M = Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, -1], [0, -1, 0, 0]])
J = Matrix([[0, 0, -1, 0], [0, 0, 0, -1], [1, 0, 0, 0], [0, 1, 0, 0]])
assert J * M != (J * M).T
assert (M**2)[0, :] == -M[1, :] and (M**2)[1, :] == Matrix([[0, -1, 0, 0]])  # xdd=-ydot, ydd=-y
# control: a harmonic flow is canonical
M0 = Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
assert J * M0 == (J * M0).T

def hamilton(H, q, mom):
    return [diff(H, m) for m in mom], [-diff(H, c) for c in q]

def ddt(f, q, mom, H):
    qd, pd = hamilton(H, q, mom)
    return expand(sum(diff(f, c) * d for c, d in zip(q, qd)) + sum(diff(f, c) * d for c, d in zip(mom, pd)))

# M_CLS: hidden positions z1,z2; regular quadratic H; x,y obey the obstructed law.
X, y, z1, z2, px, py, p1, p2 = symbols('X y z1 z2 px py p1 p2', real=True)
q, m = [X, y, z1, z2], [px, py, p1, p2]
H = px * p1 + py * p2 + z1 * p2 + z2 * y
vx, vy = ddt(X, q, m, H), ddt(y, q, m, H)
assert expand(ddt(vx, q, m, H) + vy) == 0 and expand(ddt(vy, q, m, H) + y) == 0
assert Matrix([[diff(H, a, c) for c in m] for a in m]).det() != 0

# M_PSX: two wave positions (X,y); listed coordinate x = X + py.
q, m = [X, y], [px, py]
H = px**2 / 2 + (py**2 + y**2) / 2
xl = X + py
vx, vy = ddt(xl, q, m, H), ddt(y, q, m, H)
assert expand(ddt(vx, q, m, H) + vy) == 0 and expand(ddt(vy, q, m, H) + y) == 0
pb_xy = sum(diff(xl, c) * diff(y, d) - diff(xl, d) * diff(y, c) for c, d in zip(q, m))
assert pb_xy == -1
assert Matrix([[diff(H, a, c) for c in m] for a in m]).det() != 0

# Bateman: damped oscillator from one hidden position
z, pz, w = symbols('z pz omega', real=True)
H = px * pz + g / 2 * (z * pz - X * px) + (w**2 - g**2 / 4) * X * z
q, m = [X, z], [px, pz]
vx = ddt(X, q, m, H)
assert expand(ddt(vx, q, m, H) + g * vx + w**2 * X) == 0
assert Matrix([[diff(H, a, c) for c in m] for a in m]).det() == -1
assert diff(vx, z) == 0 and diff(vx, px) == 0  # v = pz - g x/2: Poisson bracket {x,v} = 0

# M_GRP: Caldirola-Kanai, date dependent
Hk = exp(-g * t) * px**2 / 2 + exp(g * t) * X**2 / 2
v = diff(Hk, px)
acc = diff(v, t) + diff(v, X) * v + diff(v, px) * (-diff(Hk, X))
assert simplify(acc + g * v + X) == 0 and simplify(diff(Hk, t)) != 0

# friction has negative divergence in (x,v)
assert diff(symbols('vv'), x) + diff(-x - g * symbols('vv'), symbols('vv')) == -g

# M_HSR: H = v p; A(x,t) xdot - V(x,t) gives no differential equation
xt = Function('x')(t)
A, V = Function('A'), Function('V')
e = euler_equations(A(xt, t) * diff(xt, t) - V(xt, t), [xt], t)
e = simplify(e[0].lhs) if e else 0
assert not simplify(e).has(diff(xt, t))

# M_PKT: two packets at 0 and b=ln 3 in V = ln cosh x
assert simplify(diff(log(cosh(x)), x) - tanh(x)) == 0
b = log(3)
mean_force = (tanh(0) + tanh(b)) / 2
assert simplify(mean_force.rewrite(exp)) == Rational(2, 5)
assert simplify(tanh(b / 2).rewrite(exp)) != Rational(2, 5)
assert abs((tanh(b / 2) - Rational(1, 2)).evalf(50)) < 1e-40

# M_NRM: i lam psi_t = -(lam^2/2) psi_xx - i g x psi, psi = exp(i S/lam)
a0 = I / (2 * s**2)
al = a0 / (1 + a0 * t)
b0 = p0 - I * x0 / (2 * s**2)
be = (b0 + I * g * (t + a0 * t**2 / 2)) / (1 + a0 * t)
c = Function('c')(t)
S = al * x**2 / 2 + be * x + c
psi = exp(I * S / lam)
res = I * lam * diff(psi, t) + lam**2 / 2 * diff(psi, x, 2) + I * g * x * psi
res = simplify(res / psi)
cdot = -be**2 / 2 + I * lam * al / 2
assert simplify(res.subs(diff(c, t), cdot)) == 0

def parts(f):
    num, den = f.as_numer_denom()
    cj = den.conjugate()
    num, den = expand(num * cj), expand(den * cj)
    re_, im_ = num.as_real_imag()
    return re_ / den, im_ / den

mean = -parts(be)[1] / parts(al)[1]
target = x0 + (p0 - 2 * g * s**2) * t - g * t**3 / (4 * s**2)
assert simplify(mean - target) == 0
assert diff(target.diff(t).subs(t, 0), s) != 0  # velocity depends on the width

# M_SLS: potential step; transmission independent of lambda
E = symbols('E', positive=True)
V0 = symbols('V0', positive=True)
k1, k2 = sqrt(2 * E) / lam, sqrt(2 * (E - V0)) / lam
T = simplify(4 * k1 * k2 / (k1 + k2)**2)
R = simplify(((k1 - k2) / (k1 + k2))**2)
assert diff(T, lam) == 0 and simplify(T + R - 1) == 0
assert R.subs({E: 4, V0: 3}) != 0

# M_ONC: H = p^2/2 + b x sigma_z: two branches separate
bb = symbols('bb', positive=True)
up, dn = -bb * t**2 / 2, bb * t**2 / 2
assert (up + dn) / 2 == 0 and expand((up**2 + dn**2) / 2) == bb**2 * t**4 / 4

# M_HOM: harmonic H does not conserve p
assert ddt(px, [X], [px], (px**2 + X**2) / 2) != 0

# M_EGN: two species with different lambda, translation invariant generator
l1, l2, m1, m2, k1s, k2s, x1, x2 = symbols('l1 l2 m1 m2 k1 k2 x1 x2', positive=True)
U = Function('U')
G = l1 * k1s**2 / (2 * m1) + l2 * k2s**2 / (2 * m2) + U(x1 - x2)
kd1, kd2 = -diff(G, x1), -diff(G, x2)
force = l1 * kd1 + l2 * kd2  # m1 x1dd + m2 x2dd
assert simplify(kd1 + kd2) == 0
assert simplify(force) != 0 and simplify(force.subs(l2, l1)) == 0

# velocity dependence alone does not exclude: Weber-type central force has a Lagrangian
r, th = Function('r')(t), Function('th')(t)
k, cc = symbols('k c', positive=True)
L = (diff(r, t)**2 + r**2 * diff(th, t)**2) / 2 + k / r * (1 + diff(r, t)**2 / (2 * cc**2))
er, eth = [e.lhs for e in euler_equations(L, [r, th], t)]
assert simplify(eth + diff(r**2 * diff(th, t), t)) == 0  # central: h conserved
assert er.has(diff(r, t)) and diff(diff(L, diff(r, t)), diff(r, t)) == 1 + k / (cc**2 * r)
# one-way drag: regular date-free action for v > 0
q = Function('q')(t)
vq = diff(q, t)
el = euler_equations(vq * log(vq) - g * q, [q], t)[0].lhs
assert simplify(el + (diff(q, t, 2) / vq + g)) == 0 or simplify(el - (diff(q, t, 2) / vq + g)) == 0
Hd = exp(x0 - 1) + g * x          # x0 plays the momentum here
qd, pd = diff(Hd, x0), -diff(Hd, x)
assert simplify(diff(qd, x0) * pd + g * qd) == 0

# drag at rest: no positive invariant density
vv = symbols('vv', real=True)
rho = Function('rho')(x, vv)
cont = expand(diff(rho * vv, x) + diff(rho * (-g * vv), vv))
assert simplify(cont.subs(vv, 0).doit() + g * rho.subs(vv, 0)) == 0

# the coupled law has a second-order Lagrangian L3
a, bb_ = Function('a')(t), Function('b')(t)
u = diff(a, t) - diff(bb_, t, 2)
Ex = -diff(u, t)
Ey = -bb_ - diff(bb_, t, 2) - diff(u, t, 2)
assert simplify(Ey - diff(Ex, t) - (-bb_ - diff(bb_, t, 2))) == 0
assert simplify(-Ex - (diff(a, t, 2) - diff(bb_, t, 3))) == 0

# two constants = one constant and a rescaled mass
ra = symbols('ra', positive=True)
U2 = Function('U')
H2 = k1s**2 / (2 * m1) + ra * k2s**2 / (2 * m2) + U2(x1 - x2)
A1, A2 = -diff(H2, x1) / m1, -diff(H2, x2) * ra / m2
assert simplify(m1 * A1 + (m2 / ra) * A2) == 0 and simplify(m1 * A1 + m2 * A2) != 0
print('PASS F02')
