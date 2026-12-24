"""R328: Schwarzschild as a clock without matter. G = c = 1, signature -+++. Exact, except item 6 (arithmetic on opened values)."""
import sympy as sp

t, r, th, ph, V, X, Y, U = sp.symbols("t r theta phi V X Y U")
M, k = sp.symbols("M k", positive=True)
N4 = range(4)


def geometry(g, c):
    gi = g.inv()
    G = [[[sp.together(sum(gi[a, d] * (sp.diff(g[d, b], c[e]) + sp.diff(g[d, e], c[b]) - sp.diff(g[b, e], c[d]))
                           for d in N4) / 2) for e in N4] for b in N4] for a in N4]
    return gi, G


def riem(G, c, a, b, m, n):  # R^a_{bmn}
    return sp.diff(G[a][n][b], c[m]) - sp.diff(G[a][m][b], c[n]) + sum(
        G[a][m][e] * G[e][n][b] - G[a][n][e] * G[e][m][b] for e in N4)


def ricci(G, c, b, n):
    return sum(riem(G, c, a, b, a, n) for a in N4)


x = [t, r, th, ph]
f = 1 - 2 * M / r
g = sp.diag(-f, 1 / f, r**2, r**2 * sp.sin(th)**2)
gi, G = geometry(g, x)
assert all(sp.simplify(ricci(G, x, a, b)) == 0 for a in N4 for b in N4)

# 1. Conformal Ricci rule for g/u^2, u an arbitrary function of all four coordinates.
u = sp.Function("u")(*x)
_, Gt = geometry(g / u**2, x)
H = sp.Matrix(4, 4, lambda a, b: sp.diff(u, x[a], x[b]) - sum(G[e][a][b] * sp.diff(u, x[e]) for e in N4))
box = sum(gi[a, b] * H[a, b] for a in N4 for b in N4)
du2 = sum(gi[a, b] * sp.diff(u, x[a]) * sp.diff(u, x[b]) for a in N4 for b in N4)
for a in N4:
    for b in range(a, 4):
        diff = ricci(Gt, x, a, b) - (2 * H[a, b] / u + g[a, b] * (box / u - 3 * du2 / u**2))
        assert sp.simplify(sp.together(diff)) == 0, (a, b)

# 2. Mixed Riemann components R^{ab}{}_{ab}: all nonzero, and no other independent ones.
pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
mix = sp.Matrix(6, 6, lambda i, j: sp.simplify(gi[pairs[i][1], pairs[i][1]] * riem(G, x, pairs[i][0], pairs[i][1], *pairs[j])))
w = M / r**3
assert mix == sp.diag(2 * w, -w, -w, -w, -w, 2 * w)
# Hence R_{abcd} v^d = 0 for all a,b,c forces every v^d = 0 (take (c,d) = (a,b)).
assert {d for p in pairs for d in p} == set(N4)

# 3. Type D (Kerr included): Weyl tensor in a principal orthonormal frame, E + iB = (a+ib) diag(-2,1,1).
a_, b_ = sp.symbols("a b", real=True)
v = sp.symbols("v0:4")
eta = [-1, 1, 1, 1]
E, B = a_ * sp.diag(-2, 1, 1), b_ * sp.diag(-2, 1, 1)
Q = sp.Matrix(sp.BlockMatrix([[E, B], [B, -E]]))
bi = [(0, 1), (0, 2), (0, 3), (2, 3), (3, 1), (1, 2)]


def C(p, q, m, n):
    def idx(i, j):
        if (i, j) in bi:
            return bi.index((i, j)), 1
        if (j, i) in bi:
            return bi.index((j, i)), -1
        return None, 0
    (i, s), (j, z) = idx(p, q), idx(m, n)
    return 0 if s * z == 0 else s * z * Q[i, j]


# Weyl trace-free check for this frame form.
assert all(sp.expand(sum(eta[p] * C(p, q, p, s) for p in N4)) == 0 for q in N4 for s in N4)
eqs = [sum(C(p, q, m, n) * v[n] for n in N4) for p, q in bi for m in N4]
A = sp.Matrix([[sp.diff(e, vv) for vv in v] for e in eqs])
gram = (A.T * A).expand()
assert gram.is_diagonal()
assert all(sp.factor(gram[i, i] / (a_**2 + b_**2)).is_positive for i in N4)

# 4. Negative control: a plane wave. d/dV is annihilated by the whole Riemann tensor, and g/U^2 is vacuum too.
y = [U, V, X, Y]
h = sp.Function("h")(U)
pp = sp.Matrix([[h * (X**2 - Y**2), -1, 0, 0], [-1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
_, Gp = geometry(pp, y)
assert all(sp.simplify(riem(Gp, y, a, b, m, 1)) == 0 for a in N4 for b in N4 for m in N4)
assert any(sp.simplify(riem(Gp, y, a, b, m, 2)) != 0 for a in N4 for b in N4 for m in N4)

# 5. Scaling: k^2 g(M) is g(kM) in coordinates T = k t, rho = k r.
J = sp.diag(1 / k, 1 / k, 1, 1)
gkm = g.subs({M: k * M, r: k * r}, simultaneous=True)
gkm_back = sp.diag(k, k, 1, 1).T * gkm * sp.diag(k, k, 1, 1)
assert sp.simplify(gkm_back - k**2 * g) == sp.zeros(4)

# 6. Ringing, l = 2 fundamental mode, M omega = 0.3737 - 0.0890 i (arXiv 0905.2975).
wr, wi = sp.Rational(3737, 10000), sp.Rational(890, 10000)
P, tau = 2 * sp.pi / wr, 1 / wi
assert abs(sp.N(P) - 16.81) < 0.01 and abs(sp.N(tau) - 11.24) < 0.01
assert abs(sp.N(sp.exp(-P / tau)) - 0.224) < 0.001 and abs(sp.N(wr / (2 * wi)) - 2.10) < 0.01

# 7. Circular light orbit r = 3M: null and geodesic, period 6 sqrt(3) pi M.
Om = 1 / (3 * sp.sqrt(3) * M)
vel = [1, 0, 0, Om]
at = {r: 3 * M, th: sp.pi / 2}
assert sp.simplify(sum(g[a, a] * vel[a]**2 for a in N4).subs(at)) == 0
assert all(sp.simplify(sum(G[a][b][c] * vel[b] * vel[c] for b in N4 for c in N4).subs(at)) == 0 for a in N4)
assert sp.simplify(2 * sp.pi / Om - 6 * sp.sqrt(3) * sp.pi * M) == 0

# 8. Binary, leading order (Peters; eq. 12 of arXiv 1310.1528, e = 0, G = c = 1).
eta_, R = sp.symbols("eta R", positive=True)        # R = separation
Pb = 2 * sp.pi * sp.sqrt(R**3 / M)
dPdt = -sp.Rational(192, 5) * sp.pi * (2 * sp.pi * M / Pb)**sp.Rational(5, 3) * eta_
dRdt = dPdt / sp.diff(Pb, R)
assert sp.simplify(dRdt + sp.Rational(64, 5) * eta_ * M**3 / R**3) == 0
s = sp.symbols("s", positive=True)
Nm = sp.integrate((1 / Pb).subs(R, s) / (-dRdt).subs(R, s), (s, 0, R))
assert sp.simplify(Nm - (R / M)**sp.Rational(5, 2) / (64 * sp.pi * eta_)) == 0
drift = sp.N((-dPdt).subs({R: 1000 * M, eta_: sp.Rational(1, 4)}))
assert 9e-7 < drift < 1e-6

assert 6e5 < sp.N(Nm.subs({R: 1000 * M, eta_: sp.Rational(1, 4)})) < 7e5

# 9. Midpoint of an equal-mass binary, Newtonian order: tidal tensor of two masses M/2 at distance R/2.
xs = sp.symbols("x1:4")
phi = sp.symbols("phi", real=True)
n = sp.Matrix([sp.cos(phi), sp.sin(phi), 0])
Phi = -sum((M / 2) / sp.sqrt(sum((xs[i] - q * R / 2 * n[i])**2 for i in range(3))) for q in (1, -1))
Eij = sp.Matrix(3, 3, lambda i, j: sp.simplify(sp.diff(Phi, xs[i], xs[j]).subs({v_: 0 for v_ in xs})))
assert sp.simplify(Eij - 8 * M / R**3 * (sp.eye(3) - 3 * n * n.T)) == sp.zeros(3)
# It repeats after half a turn, not after a quarter turn.
assert sp.simplify(Eij.subs(phi, phi + sp.pi) - Eij) == sp.zeros(3)
assert sp.simplify(Eij.subs(phi, phi + sp.pi / 2) - Eij) != sp.zeros(3)

print("PASS R328")
