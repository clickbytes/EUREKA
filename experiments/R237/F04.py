"""R237/F04 exact checks: from universal coupling to one metric."""
import itertools
import sympy as sp

R4 = range(4)
eta = sp.diag(-1, 1, 1, 1)
x = sp.symbols('t x y z')
t, X, Y, Z = x

# (1) Algebraic covariant symmetric tensors: F(eta) Lorentz invariant => F(eta) = c eta
S = {(i, j): sp.Symbol(f'F{i}{j}') for i in R4 for j in R4 if i <= j}
F = sp.Matrix(4, 4, lambda i, j: S[(min(i, j), max(i, j))])
gens = []
for i, j in itertools.combinations(R4, 2):
    w = sp.zeros(4); w[i, j] = 1; w[j, i] = -1
    gens.append(eta*w)
def inv_dim(gs):
    eqs = [e for A in gs for e in (A.T*F + F*A)]
    mat, _ = sp.linear_eq_to_matrix(eqs, list(S.values()))
    return mat.T.shape[0] - mat.rank()
assert inv_dim(gens) == 1
assert inv_dim([A for A, (i, j) in zip(gens, itertools.combinations(R4, 2)) if i > 0]) == 2  # rotations only

# (2) Noether identity of the Einstein density to second order
h = [[0]*4 for _ in R4]
seeds = {(0, 0): X*Y + Z**2*X, (0, 1): t*Z + Y**2, (0, 2): X**2*t, (0, 3): Y*Z*t,
         (1, 1): t**2 + Y*Z, (1, 2): Z**3 + t*X, (1, 3): X*Y*t, (2, 2): X**3 + t*Z**2,
         (2, 3): t**2*X + Y, (3, 3): Y**3 + t*X*Y}
for (i, j), e in seeds.items():
    h[i][j] = h[j][i] = e
e_ = eta
hud = [[sum(e_[a, c]*h[c][b] for c in R4) for b in R4] for a in R4]
# inverse metric: orders 0, 1
gi0 = [[e_[a, b] for b in R4] for a in R4]
gi1 = [[-sum(hud[a][c]*e_[c, b] for c in R4) for b in R4] for a in R4]
low = [[[(sp.diff(h[d][c], x[b]) + sp.diff(h[d][b], x[c]) - sp.diff(h[b][c], x[d]))/2
         for c in R4] for b in R4] for d in R4]
G1c = [[[sp.expand(sum(gi0[a][d]*low[d][b][c] for d in R4)) for c in R4] for b in R4] for a in R4]
G2c = [[[sp.expand(sum(gi1[a][d]*low[d][b][c] for d in R4)) for c in R4] for b in R4] for a in R4]
def ricci_lin(G, b, c):
    return sum(sp.diff(G[a][b][c], x[a]) - sp.diff(G[a][b][a], x[c]) for a in R4)
def ricci_quad(b, c):
    return sum(G1c[a][a][d]*G1c[d][b][c] - G1c[a][c][d]*G1c[d][b][a] for a in R4 for d in R4)
Ric1 = sp.Matrix(4, 4, lambda b, c: sp.expand(ricci_lin(G1c, b, c)))
Ric2 = sp.Matrix(4, 4, lambda b, c: sp.expand(ricci_lin(G2c, b, c) + ricci_quad(b, c)))
g0 = sp.Matrix(gi0); g1 = sp.Matrix(gi1); H = sp.Matrix(4, 4, lambda i, j: h[i][j])
tr = (g0*H).trace()
R1 = sp.expand((g0*Ric1).trace())
R2 = sp.expand((g0*Ric2).trace() + (g1*Ric1).trace())
low1 = Ric1 - e_*R1/2
low2 = Ric2 - (e_*R2 + H*R1)/2
up1 = (g0*low1*g0).applyfunc(sp.expand)
up2 = (g0*low2*g0 + g1*low1*g0 + g0*low1*g1).applyfunc(sp.expand)
E1 = up1
E2 = (up2 + up1*tr/2).applyfunc(sp.expand)     # sqrt(-g) = 1 + tr/2
assert any(v != 0 for v in E1)
for nu in R4:
    assert sp.expand(sum(sp.diff(E1[m, nu], x[m]) for m in R4)) == 0
    second = sum(sp.diff(E2[m, nu], x[m]) for m in R4) \
        + sum(G1c[nu][a][b]*E1[a, b] for a in R4 for b in R4)
    assert sp.expand(second) == 0
# negative control: without the connection term the identity fails
assert any(sp.expand(sum(sp.diff(E2[m, nu], x[m]) for m in R4)) != 0 for nu in R4)

# (3) Matter side: kappa_a (kappa_a - kappa_h) = 0
ka, kh, D, Ta = sp.symbols('ka kh D Ta')     # D = Gamma1[h] contracted with T_a
lhs = -kh*D*(ka*Ta/2)          # divergence of the left side on shell
rhs = (ka/2)*(-ka*D*Ta)        # divergence of the source on the matter equations
assert set(sp.solve(sp.factor(lhs - rhs), ka)) == {0, kh}

# (4) Curvature coupling: Kretschmann scalar of Schwarzschild and the fall difference
T, r, th, ph, M = sp.symbols('T r theta phi M', positive=True)
y = [T, r, th, ph]
f = 1 - 2*M/r
g = sp.diag(-f, 1/f, r**2, r**2*sp.sin(th)**2); gi = g.inv()
Gam = [[[sp.simplify(sum(gi[a, d]*(sp.diff(g[d, b], y[c]) + sp.diff(g[d, c], y[b]) - sp.diff(g[b, c], y[d]))
                         for d in R4)/2) for c in R4] for b in R4] for a in R4]
def Riem(a, b, c, d):
    return sp.diff(Gam[a][b][d], y[c]) - sp.diff(Gam[a][b][c], y[d]) + \
        sum(Gam[a][c][e]*Gam[e][b][d] - Gam[a][d][e]*Gam[e][b][c] for e in R4)
K = 0
for a, b, c, d in itertools.product(R4, repeat=4):
    v = Riem(a, b, c, d)
    if v != 0:
        K += v**2 * g[a, a]*gi[b, b]*gi[c, c]*gi[d, d]
K = sp.simplify(K)
assert K == 48*M**2/r**6
aX, aY, l = sp.symbols('aX aY ell')
dacc = -sp.diff(sp.log(1 + aX*l**4*K) - sp.log(1 + aY*l**4*K), r)
assert sp.simplify(sp.together(dacc/l**4).subs(l, 0) - 288*M**2*(aX - aY)/r**7) == 0
# K has no term linear in the weak field (it is M^2)
assert K.subs(M, 0) == 0 and sp.diff(K, M).subs(M, 0) == 0
print('F04 ok')
