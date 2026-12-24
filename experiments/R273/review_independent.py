#!/usr/bin/env python
"""R273 independent reviewer checks. Exact algebra only. No author code, no live register."""
import itertools
import sympy as sp

t, x, y, z, kap, eps = sp.symbols('t x y z kappa epsilon')
X, sp3 = [t, x, y, z], (x, y, z)
grad = lambda f: sp.Matrix([sp.diff(f, v) for v in sp3])
curl = lambda V: sp.Matrix([sp.diff(V[2], y) - sp.diff(V[1], z), sp.diff(V[0], z) - sp.diff(V[2], x),
                            sp.diff(V[1], x) - sp.diff(V[0], y)])

# 1. FR06 model of F01: 3+1 form of d_mu F^{mu nu} + kappa *F^{nu mu} A_mu = 0, A_mu = (-phi, a)
phi = sp.Function('phi')(*X)
a = sp.Matrix([sp.Function(f'a{i}')(*X) for i in range(3)])
low = [-phi] + list(a)
eta = sp.diag(-1, 1, 1, 1)
F = sp.Matrix(4, 4, lambda m, n: sp.diff(low[n], X[m]) - sp.diff(low[m], X[n]))
Fup = eta * F * eta
dual = sp.Matrix(4, 4, lambda m, n: sum(sp.LeviCivita(m, n, r, s) * F[r, s]
                 for r in range(4) for s in range(4)) / 2)
eq = [sum(sp.diff(Fup[m, n], X[m]) for m in range(4)) + kap * sum(dual[n, m] * low[m] for m in range(4))
      for n in range(4)]
E, B = -grad(phi) - a.diff(t), curl(a)
divE = sum(sp.diff(E[i], v) for i, v in enumerate(sp3))
assert sp.expand(eq[0] + (divE - kap * a.dot(B))) == 0                 # Gauss: div E = kappa a.B
ev = E.diff(t) - curl(B) + kap * (phi * B - a.cross(E))                # dt E = curl B - kappa(phi B - a x E)
assert all(sp.expand(eq[i + 1] - ev[i]) == 0 for i in range(3))
# Preserving E.B = 0 fixes the potential: kappa phi = [B.curlB - E.curlE + kappa B.(a x E)] / B^2.
# Admissible small data: E = 0, a = eps z grad(y + x z). Then a.B = 0, so Gauss holds.
a0 = eps * z * grad(y + x * z)
B0 = curl(a0)
assert sp.expand(a0.dot(B0)) == 0
kphi = sp.simplify(B0.dot(curl(B0)) / B0.dot(B0))
assert kphi == 1 / (1 + z**2) and not kphi.has(eps)                    # order one for any amplitude
extra = sp.simplify(-kphi * B0 / eps)                                   # departure from Maxwell at FIRST order
assert extra != sp.zeros(3, 1) and not extra.has(eps)
assert sp.simplify(B0.dot(curl(B0) - kphi * B0)) == 0                  # E.B stays zero

# 2. FR01 ACT, literal reading of CON: any frame-covariant conserved energy-momentum.
# Free actions give m = A (K = 1). The reaction conserves sum w*A*gamma(1, v).
g = sp.Rational(5, 4); v = sp.Rational(3, 5)
assert g**2 * (1 - v**2) == 1
w_in, A_in, w_out, A_out = 1, 3, sp.Rational(6, 5), 1
assert w_in * A_in == 2 * w_out * A_out * g                            # energy; momenta +-v cancel
Q = 2 * A_out * (g - 1)                                                 # kinetic energy of the free actions
release_law = -(2 * A_out - A_in)
assert Q == sp.Rational(1, 2) and release_law == 1 and Q != release_law

# 3. FR02 velocity continuity: lambda(v) L(v) with reflection and inverse forces lambda = 1
lam = sp.symbols('lam', positive=True)
assert sp.solve(sp.Eq(lam, 1 / lam), lam) == [1]

# 4. FR16: flat spatial slices do not force Lambda = 0 (de Sitter), d = 2 and 3
H = sp.symbols('H', positive=True)
for d in (2, 3):
    c = [t, x, y, z][:d + 1]
    G = sp.diag(-1, *([sp.exp(2 * H * t)] * d)); Gi = G.inv(); n = d + 1
    Gam = [[[sum(Gi[i, l] * (sp.diff(G[l, j], c[k]) + sp.diff(G[l, k], c[j]) - sp.diff(G[j, k], c[l]))
                 for l in range(n)) / 2 for k in range(n)] for j in range(n)] for i in range(n)]
    Ric = sp.Matrix(n, n, lambda j, k: sp.simplify(sum(
        sp.diff(Gam[i][j][k], c[i]) - sp.diff(Gam[i][j][i], c[k])
        + sum(Gam[i][i][l] * Gam[l][j][k] - Gam[i][k][l] * Gam[l][j][i] for l in range(n))
        for i in range(n))))
    R = sum(Gi[i, j] * Ric[i, j] for i in range(n) for j in range(n))
    Lam = sp.Rational(d * (d - 1), 2) * H**2
    assert (Ric - R * G / 2 + Lam * G).applyfunc(sp.simplify) == sp.zeros(n)
    assert Lam != 0

# 5. FR45: own third-order Lindstedt for relativistic near-circle orbits (c = m = 1, u = 1/r)
s, b = sp.symbols('s b', positive=True)          # s = v^2 on the circle, b = apsidal frequency
u = sp.symbols('u')
dsdu = 2 * s * (1 - s) * (2 - s - b**2) / ((2 - s) * u)     # from omega^2 = b^2 on every circle
gfun = s / sp.sqrt(1 - s) / u                                # g = f/u^2
D = lambda f: sp.diff(f, u) + sp.diff(f, s) * dsdu
gs = [gfun]
for _ in range(3):
    gs.append(sp.together(D(gs[-1])))
g0, g1, g2, g3 = [sp.simplify(e.subs(u, 1)) for e in gs]
gam = 1 / sp.sqrt(1 - s); h2 = gam * g0
assert sp.simplify(1 - (g0**2 + gam * g1) / h2 - b**2) == 0  # linear frequency
# h^2(u''+u) = (E-V) g, dV/du = -g, fixed h, energy E = E0 + dE
A, dx, dE = sp.symbols('A dx dE')
Vdiff = g0 * dx + g1 * dx**2 / 2 + g2 * dx**3 / 6
force = sp.expand((gam + dE + Vdiff) * (g0 + g1 * dx + g2 * dx**2 / 2 + g3 * dx**3 / 6) / h2 - (1 + dx))
assert sp.simplify(force.coeff(dE, 0).coeff(dx, 0)) == 0
# turning point dx = A fixes dE to order A^2
dEv = (h2 * b**2 / (2 * gam)) * A**2
tp = (gam + dE + g0 * A + g1 * A**2 / 2)**2 - 1 - h2 * (1 + A)**2
assert sp.simplify(sp.series(tp.subs(dE, dEv), A, 0, 3).removeO()) == 0
F2 = force.coeff(dE, 0).coeff(dx, 2); F3 = force.coeff(dE, 0).coeff(dx, 3)
c0 = force.coeff(dE, 1).coeff(dx, 0) * dEv / A**2          # constant shift per A^2
c1 = force.coeff(dE, 1).coeff(dx, 1) * dEv / A**2          # linear shift per A^2
# x'' + b^2 x = c0 A^2 + c1 A^2 x + F2 x^2 + F3 x^3, x = A cos(th) + A^2 x2, th = W t
th, p, q, w2 = sp.symbols('th p q w2')
x1 = sp.cos(th); x2 = p + q * sp.cos(2 * th)
o2 = sp.expand(b**2 * (sp.diff(x2, th, 2) + x2) - c0 - F2 * x1**2)
o2 = sp.expand(o2.rewrite(sp.exp))
z_ = sp.symbols('Z')
four = lambda e: sp.expand(e.subs(sp.exp(sp.I * th), z_).subs(sp.exp(-sp.I * th), 1 / z_)
                           .subs({sp.exp(2 * sp.I * th): z_**2, sp.exp(-2 * sp.I * th): z_**-2}))
p0 = sp.solve((b**2 * p - c0 - F2 / 2), p)[0]
q0 = sp.solve((b**2 * (-3 * q) - F2 / 2), q)[0]
# first harmonic at third order: -w2 cos - [c1 cos + 2 F2 x1 x2 + F3 cos^3]_1 = 0
first = -w2 - (c1 + 2 * F2 * (p0 + q0 / 2) + F3 * sp.Rational(3, 4))
shift = sp.together(sp.solve(first, w2)[0])
N = 10 * F2**2 + 9 * b**2 * F3 + 24 * F2 * c0 + 12 * b**2 * c1
assert sp.simplify(shift * (-12 * b**2) / 1 - N) == 0
Nn = sp.factor(sp.together(N)); P = sp.Poly(sp.numer(Nn), s)
assert P.degree() == 5 and sp.simplify(P.LC() / b**4) in (5, -5)
assert sp.simplify(sp.factor(Nn.subs(s, 0)) / (b**4 * (1 - b**2) * (4 - b**2))).free_symbols == set()
cub = 6 * s**3 - 9 * s**2 + 6 * s - 4
on = sp.factor(sp.numer(sp.together(Nn.subs(b, sp.sqrt(2 - s)))))
assert sp.rem(on, cub, s) == 0 and sp.Poly(cub, s).is_irreducible

# 6. FR21: n.p > 0 on the future hyperboloid (Cauchy-Schwarz in one angle)
k, m, c = sp.symbols('k m c', real=True)
n0, p0_ = sp.sqrt(1 + k**2), sp.sqrt(1 + m**2)
assert sp.expand((n0 * p0_)**2 - (k * m)**2) == 1 + k**2 + m**2

# Second round (2026-12-24)
# 7. FR45: without an existing stable orbit, "closes all orbits near every circle" is empty.
# omega^2 = 3 + r f'/f - s. For f = k r^-n with n >= 3 no circle is stable, at any speed.
r, n3 = sp.symbols('r n3', positive=True)
for n_ in (3, 4, 5):
    f = r**-n_
    om2 = sp.simplify(3 + r * sp.diff(f, r) / f - s)
    assert om2 == 3 - n_ - s and om2.is_negative
assert sp.simplify(3 + r * sp.diff(1 / r, r) * r - s) == 2 - s      # control: k/r has stable circles

# 8. FR12 LOC with a change of species: one event vertex (X) joins an incoming and two outgoing
# discrete lines, with couplings between all times. Shift invariance includes the vertex.
a0, a1, b1, b2, c1, c2, X = sp.symbols('a0 a1 b1 b2 c1 c2 X')
S = ((X - a1)**2 + (a1 - a0)**2 + (b1 - X)**2 + (b2 - b1)**2 + (c1 - X)**2 + (c2 - c1)**2
     + (a0 - b2)**4 + (a1 - c2)**2 * (b1 - X)**2)
ends, inner = (a0, b2, c2), (a1, b1, c1, X)
assert sp.expand(sum(sp.diff(S, q) for q in ends + inner)) == 0     # so EL at inner and X gives end balance
assert sp.expand(sum(sp.diff(S + X**2, q) for q in ends + inner)) != 0   # control: a pinned vertex

print('PASS R273 independent review checks')
