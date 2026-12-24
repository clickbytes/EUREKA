"""R260 reviewer checks. Exact algebra only. Imports nothing from the author."""
import sympy as sp

R = sp.Rational
k, w, g, N = sp.symbols("k omega g N", positive=True)

# 1. All-to-all coupling J=g/N: the pair sum is UNIFORMLY bounded by g, yet gapped.
#    So "sum |J| < infinity" for each volume (or uniformly) does not give a gapless branch.
for n in (4, 6, 12):
    total = sum(g/n for r in range(1, n))
    assert sp.simplify(g - total) == g/n and (g - total).is_positive
    for m in range(1, n):
        om2 = sum(g/n*(1 - sp.cos(2*sp.pi*m*r/n)) for r in range(1, n))
        assert abs(sp.N(om2.subs(g, 1) - 1, 40)) < 1e-30
    # tail beyond a fixed range R0=1 does not get small: no volume-free dominating J
tail = lambda n: R(n - 3, n)          # sum over 2 <= r <= n-2 of 1/n
assert sp.limit((N - 3)/N, N, sp.oo) == 1 and tail(100) > R(9, 10)
# negative control: nearest neighbour has zero tail and vanishing frequency
assert sp.limit(2*(1 - sp.cos(k)), k, 0) == 0

# 2. L = (grad theta_dot)^2/2 - (grad theta)^2/2 on a chain: local, symmetric,
#    conservative, positive stiffness, and gapped for every k != 0.
n = 6
D = sp.zeros(n)
for x in range(n):
    D[x, x], D[x, (x + 1) % n] = -1, 1
K = D.T*D
G = D.T*D
one = sp.ones(n, 1)
assert G*one == sp.zeros(n, 1) and K*one == sp.zeros(n, 1)
lam = sp.Symbol("lam")
assert sp.factor((G - lam*K).det()) == 0                      # uniform mode: 0 = 0
P = sp.Matrix.hstack(*[sp.Matrix([1 if i == j else (-1 if i == n - 1 else 0)
                                  for i in range(n)]) for j in range(n - 1)])
poly = sp.factor((P.T*G*P - lam*P.T*K*P).det())
assert sp.Poly(poly, lam).degree() == n - 1 and sp.roots(sp.Poly(poly, lam)) == {1: n - 1}
# negative control: unit inertia, ring of 12, lowest nonzero omega^2 is 2-sqrt(3), not 1
low12 = 2 - 2*sp.cos(sp.pi/6)
assert sp.simplify(low12 - (2 - sp.sqrt(3))) == 0 and low12 < 1

# 3. Ferromagnet with a second-order term g>0 (so the inertia is positive definite).
mu, h = sp.symbols("mu h", positive=True)
M = sp.Matrix([[0, mu], [-mu, 0]])
det = sp.expand((-w**2*g*sp.eye(2) + sp.I*w*M + h*k**2*sp.eye(2)).det())
assert sp.expand(det - (h*k**2 - g*w**2 - mu*w)*(h*k**2 - g*w**2 + mu*w)) == 0
low = (-mu + sp.sqrt(mu**2 + 4*g*h*k**2))/(2*g)
ser = sp.series(low**2, k, 0, 6).removeO()
assert ser.coeff(k, 2) == 0 and sp.simplify(ser.coeff(k, 4) - h**2/mu**2) == 0
# so omega^2 has no k^2 term: "positive q^2 term of the dispersion" fails here
assert sp.simplify(sp.limit((mu + sp.sqrt(mu**2 + 4*g*h*k**2))/(2*g), k, 0) - mu/g) == 0

# 4. Count of vanishing branches, n=5 and r=0,1,2.
B = sp.Matrix(5, 5, lambda i, j: (2*i + 3*j*j + i*j) % 5 - 2)
gm = B.T*B + sp.eye(5)
for r in (0, 1, 2):
    Mm = sp.zeros(5)
    for a in range(r):
        Mm[2*a, 2*a + 1], Mm[2*a + 1, 2*a] = a + 1, -a - 1
    d0 = sp.Poly((-w**2*gm + sp.I*w*Mm).det(method="domain-ge").expand(), w)
    assert min(m[0] for m in d0.monoms()) == 2*(5 - r)
# negative control: g degenerate on ker M breaks the count
Mm = sp.Matrix([[0, 1, 0], [-1, 0, 0], [0, 0, 0]])
g0 = sp.diag(1, 1, 0)
assert (-w**2*g0 + sp.I*w*Mm).det() == 0

# 5. Lattice identities (spin 1/2, 3 sites).
I2 = sp.eye(2)
sx = sp.Matrix([[0, 1], [1, 0]])/2
sy = sp.Matrix([[0, -sp.I], [sp.I, 0]])/2
sz = sp.diag(1, -1)/2
def site(op, x, n=3):
    out = sp.Matrix([[1]])
    for y in range(n):
        out = sp.Matrix(sp.kronecker_product(out, op if y == x else I2))
    return out
com = lambda a, b: a*b - b*a
ph = [sp.Integer(1), R(-1, 2) + sp.sqrt(3)*sp.I/2, R(-1, 2) - sp.sqrt(3)*sp.I/2]
S = sum((ph[x]*site(sz, x) for x in range(3)), sp.zeros(8))
A = sum((ph[x]*site(sx, x) for x in range(3)), sp.zeros(8))
Sd = S.H
lhs = com(Sd, A)/3
rhs = sum((com(site(sz, x), site(sx, x)) for x in range(3)), sp.zeros(8))/3
assert (lhs - rhs).expand() == sp.zeros(8)        # volume average: no translation invariance used
# with a selecting field the k=0 double commutator is NOT zero (c'|h| term)
Q = sum((site(sz, x) for x in range(3)), sp.zeros(8))
X = sum((site(sx, x) for x in range(3)), sp.zeros(8))
H0 = -sum((site(o, x)*site(o, (x + 1) % 3) for o in (sx, sy, sz) for x in range(3)), sp.zeros(8))
assert com(H0, Q) == sp.zeros(8)
assert com(com(Q, H0 - h*X), Q) != sp.zeros(8)

# 6. Explicit breaking of a ferromagnet: gap = h, so gap^2 is not proportional to h.
gap = h
assert sp.limit(gap**2/h, h, 0) == 0

# 7. Crystal: translations and rotations of a periodic density are independent functions.
x, y = sp.symbols("x y")
rho = sp.cos(x) + sp.cos(y) + sp.cos(x + y)/3
gens = [rho.diff(x), rho.diff(y), x*rho.diff(y) - y*rho.diff(x)]
pts = [(sp.pi/2, 0), (sp.pi/3, sp.pi/2), (sp.pi/6, sp.pi/3)]
mat = sp.Matrix([[f.subs({x: a, y: b}) for f in gens] for a, b in pts])
assert sp.simplify(mat.det()) != 0                  # 3 broken generators, 2 displacement fields

# 8. Abelian Higgs (A3, pi) block: frequencies 0 and k^2+m^2.
m = sp.Symbol("m", positive=True)
block = sp.Matrix([[m**2, -sp.I*m*k], [sp.I*m*k, k**2]])
assert block.eigenvals() == {0: 1, k**2 + m**2: 1}

# --- second round (2026-12-24) ---
# 9. Uniformly small tails alone do not give soft modes: nearest-neighbour J_N = N^3
#    has zero tail beyond range 1, yet omega^2 at the smallest ring momentum grows.
om2 = N**3*2*(1 - sp.cos(2*sp.pi/N))
assert sp.limit(om2/N, N, sp.oo) == 4*sp.pi**2
# 10. Charged superfluid in Lagrangian form, D=2: the inertia 1/(1/chi+2 pi q^2/k)
#     vanishes (the inertia premise fails) and the mode is still gapless.
chi, q, rhos = sp.symbols("chi q rho_s", positive=True)
inertia = 1/(1/chi + 2*sp.pi*q**2/k)
assert sp.limit(inertia, k, 0) == 0 and sp.limit(rhos*k**2/inertia, k, 0) == 0
# 11. Numbers quoted from Marti et al. (arXiv:1404.5631): Larmor gap removed by the
#     rotating frame against the residual dipolar gap, both in Hz.
larmor, dipolar = R(80000), R(5, 2)
assert larmor/dipolar == 32000

print("PASS R260 review")
