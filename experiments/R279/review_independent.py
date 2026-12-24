"""Independent exact checks for the review of R279. No author code, no register.

Metric (-,+,+,+), hbar = c = 1.
"""
import sympy as sp

eta = sp.diag(-1, 1, 1, 1)
dot = lambda a, b: sp.expand((a.T * eta * b)[0])
V = lambda *x: sp.Matrix([sp.sympify(v) for v in x])
R = sp.Rational

# 1. little group of q: exponentiate the two nilpotent generators
q = V(1, 0, 0, 1)
a, b = sp.symbols('a b', real=True)
gen = lambda v: v * (eta * q).T - q * (eta * v).T       # annihilates q since q.q = q.v = 0
N = a * gen(V(0, 1, 0, 0)) + b * gen(V(0, 0, 1, 0))
assert N**3 == sp.zeros(4)
W = sp.eye(4) + N + N**2 / 2
assert sp.simplify(W.T * eta * W - eta) == sp.zeros(4) and W * q == q
for h in (1, -1):
    e = V(0, 1, h * sp.I, 0) / sp.sqrt(2)
    shift = sp.simplify(W * e - e)
    alpha = shift[0]
    assert alpha != 0 and sp.simplify(shift - alpha * q) == sp.zeros(4, 1)

# 2. exact elastic kinematics of my own: masses 3 and 8, momentum 4 in the centre frame
m2 = [9, 80]
pa, pb = V(5, 4, 0, 0), V(12, -4, 0, 0)
pa2, pb2 = V(5, 0, 4, 0), V(12, 0, -4, 0)
assert -dot(pa, pa) == 9 and -dot(pb, pb) == 128 and pa + pb == pa2 + pb2
ga, gb = sp.symbols('ga gb')
# spin two: sum eta g p = (ga - gb) * momentum transfer
Vg = -ga * pa - gb * pb + ga * pa2 + gb * pb2
assert sp.expand(Vg - (ga - gb) * (pa2 - pa)) == sp.zeros(4, 1)

# spin s: the leading term sum eta g (p.q)^(s-1) over real null q
nulls = [V(1, *n) for n in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, 0, 1))]
nulls += [V(3, 1, 2, 2), V(3, 2, -1, -2), V(7, 2, 3, 6)]
assert all(dot(n, n) == 0 for n in nulls)
for s in (2, 3, 4, 5):
    eqs = [sum(sg * g * dot(p, n)**(s - 1) for sg, g, p in
               ((-1, ga, pa), (-1, gb, pb), (1, ga, pa2), (1, gb, pb2))) for n in nulls]
    ns = sp.linear_eq_to_matrix(eqs, [ga, gb])[0].nullspace()
    assert ns == ([V(1, 1)] if s == 2 else [])

# 3. derivation of the exchange residue that the note recalls:
#    on shell, complex null q = (1,0,0,1), p.q = 0, two helicities of spin s
ua, ub, Ma, Mb, wa, wb = sp.symbols('ua ub Ma Mb wa wb', nonzero=True)
ep, em = V(0, 1, sp.I, 0) / sp.sqrt(2), V(0, 1, -sp.I, 0) / sp.sqrt(2)
mom = lambda w, M, u: V(w, sp.I * M * (u + 1 / u) / 2, M * (u - 1 / u) / 2, w)
A, B = mom(wa, Ma, ua), mom(wb, Mb, ub)
assert sp.simplify(dot(A, q)) == 0 and sp.simplify(dot(A, A) + Ma**2) == 0
assert sp.simplify(dot(A, B) + Ma * Mb * (ua / ub + ub / ua) / 2) == 0      # cosh y, e^y = ua/ub
x = ua / ub
for s in (1, 2, 3, 4):
    res = dot(A, ep)**s * dot(B, em)**s + dot(A, em)**s * dot(B, ep)**s
    want = 2 * (-Ma * Mb / 2)**s * (x**s + x**(-s)) / 2                      # 2 (-mm/2)^s cosh sy
    assert sp.simplify(res - want) == 0

# 4. several gravitons: "every species couples" does not link them
for g_a, g_b in ((V(1, 0), V(0, 2)), (V(1, 1), V(1, -1))):
    assert g_a.norm() != 0 and g_b.norm() != 0      # both species couple
    assert g_a.dot(g_b) == 0                        # tree exchange a-b cancels
    assert g_a != g_b                               # no single strength
assert V(1, 0).dot(V(1, 0)) != 0                    # control: one graviton, exchange survives

# 5. the momentum-conservation model: pi = k p is conserved
k = {'a': R(1), 'b': R(3)}
G = sp.Symbol('G', positive=True)       # coupling of the ordinary theory, per unit pi
mass = {'a': sp.Integer(3), 'b': sp.Integer(5)}
g = {n: G * k[n] for n in k}            # strength per unit p: unequal
assert g['a'] != g['b']
r = sp.Symbol('r', positive=True)


def accel(test, src):
    force = G**2 * (k[test] * mass[test]) * (k[src] * mass[src]) / (8 * sp.pi * r**2)
    return sp.simplify(force / (k[test] * mass[test]))


assert accel('a', 'b') == accel('b', 'b')           # same fall toward the same source
# identity: g (p.e)^2/(p.q) = (pi.e)^2/(pi.q) with pi = g p (coupling one for every species)
e = V(0, 1, sp.I, 0)
p = V(13, 3, 4, 0)
gg = sp.Symbol('gg', nonzero=True)
assert sp.simplify(gg * dot(p, e)**2 / dot(p, q) - dot(gg * p, e)**2 / dot(gg * p, q)) == 0

# 6. massive quantum: momentum k = sqrt(w^2 - mu^2), longitudinal part ~ (q.J)/mu
w, mu, J0, J3 = sp.symbols('w mu J0 J3', positive=True)
kk = sp.sqrt(w**2 - mu**2)
qm, eL = V(w, 0, 0, kk), V(kk, 0, 0, w) / mu
J = V(J0, 0, 0, J3)
assert sp.simplify(dot(eL, J) - (mu * J3 + kk * dot(qm, J) / mu) / w) == 0

# 7. error budget quoted on the page
assert R(27, 10)**2 < R(23, 10)**2 + R(15, 10)**2 < R(28, 10)**2
# Second round
# 8. the two-sector model against EXF: u = total momentum, a different g in each sector.
#    Each sector conserves momentum, so V = 0 and the dressed tensor soft factor is the usual one.
gA, gB = sp.symbols('gA gB')
pc, pd = V(13, 3, 4, 12), V(13, -3, -4, -12)
pc2, pd2 = V(13, 12, 3, 4), V(13, -12, -3, -4)
assert pc + pd == pc2 + pd2 and dot(pc, pc) == dot(pc2, pc2) == 0
legs = [(-1, gA, pa), (-1, gA, pb), (1, gA, pa2), (1, gA, pb2),
        (-1, gB, pc), (-1, gB, pd), (1, gB, pc2), (1, gB, pd2)]
L = sp.Matrix([[R(5, 4), R(3, 4), 0, 0], [R(3, 4), R(5, 4), 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
assert L.T * eta * L == eta
legs = [(sg, g, L * p) for sg, g, p in legs]      # a frame in which the total momentum moves
P = sum((p for sg, g, p in legs if sg < 0), sp.zeros(4, 1))
assert P == sum((p for sg, g, p in legs if sg > 0), sp.zeros(4, 1))
qq = V(7, 2, 3, 6)
e1, e2 = V(0, 3, -2, 0), V(0, *sp.Matrix([2, 3, 6]).cross(sp.Matrix([3, -2, 0])))
n1, n2 = sp.sqrt(dot(e1, e1)), sp.sqrt(dot(e2, e2))
ee = e1 / n1 + sp.I * e2 / n2
assert sp.simplify(dot(ee, ee)) == 0 and sp.simplify(dot(ee, qq)) == 0
Pi = lambda p: p - P * dot(p, qq) / dot(P, qq)
dressed = sum(sg * g * dot(ee, Pi(p))**2 / dot(p, qq) for sg, g, p in legs)
usual = sum(sg * g * dot(ee, p)**2 / dot(p, qq) for sg, g, p in legs)
assert sp.simplify(dressed - usual) == 0
# control: with unequal g inside one sector the two differ
bad = [(sg, g * (2 if i == 0 else 1), p) for i, (sg, g, p) in enumerate(legs)]
assert sp.simplify(sum(sg * g * (dot(ee, Pi(p))**2 - dot(ee, p)**2) / dot(p, qq) for sg, g, p in bad)) != 0

# 9. exchanges of spin 0, 1 and 2 cannot cancel one another at all y: 1, cosh y, cosh 2y
y = sp.Symbol('y')
fs = [sp.Integer(1), sp.cosh(y), sp.cosh(2 * y)]
assert sp.simplify(sp.wronskian(fs, y)) != 0
print('R279 review_independent PASS')
