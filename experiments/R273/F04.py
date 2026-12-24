#!/usr/bin/env python
"""R273/F04: domain clauses. Exact algebra only."""
import sympy as sp

# A. FR45: relativistic near-circle closure. c=1, m=1, u=1/r, s=v^2 on circles, b=beta.
u, s, b = sp.symbols('u s b')
ds = 2 * s * (1 - s) * (2 - s - b**2) / (2 - s)     # ds/dln u from omega=b on every circle
q = sp.sqrt(1 - s)
g = s / q / u                                       # g = f/u^2 = gamma v^2 / u
D = lambda f: sp.together(sp.diff(f, u) + sp.diff(f, s) * ds / u)
g1 = D(g); g2 = D(g1); g3 = D(g2)
g0, g1, g2, g3 = [sp.simplify(f.subs(u, 1)) for f in (g, g1, g2, g3)]
gam = 1 / q; h2 = gam * g0                          # h^2 u = gamma g
R1 = (g0**2 + gam * g1) / h2                         # y'' + y = (E-V) g / h^2
R2 = (3 * g0 * g1 + gam * g2) / h2
R3 = (3 * g1**2 + 4 * g0 * g2 + gam * g3) / h2
assert sp.simplify(1 - R1 - b**2) == 0               # linear frequency is b on the whole family
F2, F3 = R2 / 2, R3 / 6
# amplitude shift including the change of the orbit energy, dE = h^2 b^2 A^2/(2 gamma)
N = sp.factor(sp.together(10 * F2**2 + 9 * b**2 * F3 + 6 * b**2 * (b**2 * g1 + 2 * F2 * g0) / gam))
P = sp.Poly(sp.numer(N), s)
assert P.degree() == 5 and sp.factor(P.LC() / b**4) in (5, -5)   # never zero on an interval of s
# Newtonian limit s -> 0 gives (1-b^2)(4-b^2)
lim = sp.factor(N.subs(s, 0))
assert sp.simplify(lim / (b**4 * (1 - b**2) * (4 - b**2))).free_symbols == set()
# the constant-speed family s=2-b^2 (force k/r): no rational s solves the remaining cubic
rest = sp.factor(sp.numer(N).subs(b, sp.sqrt(2 - s)))
cubic = 6 * s**3 - 9 * s**2 + 6 * s - 4
assert sp.simplify(rest / ((s - 2)**3 * cubic)).free_symbols == set()
assert sp.Poly(cubic, s).is_irreducible
# control: relativistic 1/r^2 has circle frequency^2 = 1-s, which varies with radius
assert sp.diff(1 - s, s) != 0

# B. FR34: the two identities behind the virial theorem, with their signs
x, y, z, W_ = sp.symbols('x y z Omega')
pos = sp.Matrix([x, y, z])
vel = sp.Matrix([-W_ * y, W_ * x, 0])                      # uniform rotation
acc = vel.jacobian(pos) * vel
assert sp.expand(pos.dot(acc) + vel.dot(vel)) == 0          # int rho x.(v.grad)v = -2T
drift = sp.Matrix([W_, 0, 0])
assert (drift.jacobian(pos) * drift).dot(pos) == 0          # control: no rotation, no term
r = sp.symbols('r', positive=True)
P_ = (1 - r**2)**4                                          # any pressure vanishing at the surface
lhs = sp.integrate(r * sp.diff(P_, r) * 4 * sp.pi * r**2, (r, 0, 1))
assert lhs == -3 * sp.integrate(P_ * 4 * sp.pi * r**2, (r, 0, 1))
# so -2T = 3 int P + W, |W| = 3 int P + 2T > 3 int P = U

# C. FR08: field of a uniformly moving source is divergence free but not isotropic
x, y, z = sp.symbols('x y z', real=True)
beta = sp.Rational(3, 5)
den = sp.sqrt(x**2 + (1 - beta**2) * (y**2 + z**2))**3
E = [(1 - beta**2) * c / den for c in (x, y, z)]
assert sp.simplify(sum(sp.diff(E[i], c) for i, c in enumerate((x, y, z)))) == 0
assert E[0].subs({x: 1, y: 0, z: 0}) != E[1].subs({x: 0, y: 1, z: 0})
# radiation term of an accelerating source, a along z: E_th = q a sin(th) / r, divergence free at its order
r, th, a = sp.symbols('r th a', positive=True)
Erad = a * sp.sin(th) / r
assert sp.limit(r * Erad, r, sp.oo) != 0

# D. FR16: static metric with flat 2D slices has G_00 = 0 for every lapse; de Sitter slices do not force it
t, H = sp.symbols('t H')
def einstein(G, c):
    n = len(c); Gi = G.inv()
    Gam = [[[sum(Gi[i, l] * (sp.diff(G[l, j], c[k]) + sp.diff(G[l, k], c[j]) - sp.diff(G[j, k], c[l]))
             for l in range(n)) / 2 for k in range(n)] for j in range(n)] for i in range(n)]
    Ric = sp.Matrix(n, n, lambda j, k: sp.simplify(sum(
        sp.diff(Gam[i][j][k], c[i]) - sp.diff(Gam[i][j][i], c[k])
        + sum(Gam[i][i][l] * Gam[l][j][k] - Gam[i][k][l] * Gam[l][j][i] for l in range(n)) for i in range(n))))
    R = sum(Gi[i, j] * Ric[i, j] for i in range(n) for j in range(n))
    return (Ric - R * G / 2).applyfunc(sp.simplify)
Nl = sp.Function('N')(x, y)
assert einstein(sp.diag(-Nl**2, 1, 1), [t, x, y])[0, 0] == 0        # static: Lambda N^2 = 0
ds = einstein(sp.diag(-1, sp.exp(2 * H * t), sp.exp(2 * H * t)), [t, x, y])
assert ds[0, 0] == H**2                                              # flat slices, Lambda = H^2
# a single-valued lapse a + p.x on a cone of angle alpha must satisfy R p = p
p1, p2 = sp.symbols('p1 p2')
rot = lambda al: sp.Matrix([[sp.cos(al), -sp.sin(al)], [sp.sin(al), sp.cos(al)]])
assert sp.solve(list((rot(sp.pi / 2) - sp.eye(2)) * sp.Matrix([p1, p2])), [p1, p2]) == {p1: 0, p2: 0}
assert (rot(2 * sp.pi) - sp.eye(2)) == sp.zeros(2)                   # control: full turn leaves p free

# E. FR21: permutation-invariant part of the span of A_ij, with A_ji = (-1)^D A_ij
import itertools
def invariant_rank(n, D):
    pairs = list(itertools.combinations(range(n), 2))
    avg = sp.zeros(len(pairs))
    for perm in itertools.permutations(range(n)):
        for col, (i, j) in enumerate(pairs):
            a_, b_ = perm[i], perm[j]
            sign = 1 if a_ < b_ else (-1)**D
            avg[pairs.index((min(a_, b_), max(a_, b_))), col] += sign
    return avg.rank()
for n in (2, 3, 4):
    assert invariant_rank(n, 3) == 0
    assert invariant_rank(n, 2) == 1                                 # control: D = 2 has a class
print('PASS R273/F04')
