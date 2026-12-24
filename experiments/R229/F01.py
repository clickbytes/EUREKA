"""F01: exact identities behind the common-factor map. Signature (-+++)."""
import sympy as sp
from common import christoffel, scalar_curvature, zero

t, x, y, z = X = sp.symbols('t x y z', real=True)
W0 = sp.Function('w')(t, x)
Om = sp.exp(W0)                       # positive common factor
N = sp.Function('N', positive=True)(x)
f = sp.Function('f', positive=True)(t)
gh = sp.diag(-N**2, 1, f**2, 1)       # non-flat starting metric
g = Om**2 * gh
sqh, sq = N * f, Om**4 * N * f
ghi = gh.inv()
_, Gh = christoffel(gh, X)


def box(u):
    return sum(sp.diff(sqh * ghi[i, i] * sp.diff(u, X[i]), X[i]) for i in range(4)) / sqh


def dot(u, v):
    return sum(ghi[i, i] * sp.diff(u, X[i]) * sp.diff(v, X[i]) for i in range(4))


def div_of(vec):                       # partial_i (vec^i)
    return sum(sp.diff(vec[i], X[i]) for i in range(4))


R, Rh = scalar_curvature(g, X), scalar_curvature(gh, X)
W = box(Om) / Om
assert zero(R - (Rh - 6 * W) / Om**2)

# Gravity: sqrt(-g) mu^2 R/2 = sqrt(-gh) [muh^2 Rh/2 + 3 (d muh)^2] + divergence
mu = sp.symbols('mu', positive=True)
lhs = sq * mu**2 * R / 2
rhs = sqh * ((mu * Om)**2 * Rh / 2 + 3 * mu**2 * dot(Om, Om))
bdy = div_of([-3 * mu**2 * sqh * ghi[i, i] * Om * sp.diff(Om, X[i]) for i in range(4)])
assert zero(lhs - rhs - bdy)
assert not zero(lhs - sqh * (mu * Om)**2 * Rh / 2 - bdy)   # control: kinetic term is not optional

# Cosmological term and point mass weights
L, m = sp.symbols('Lambda m', positive=True)
assert zero(sq * mu**2 * L - sqh * (mu * Om)**2 * (Om**2 * L))

# Real scalar (Higgs component) with curvature coupling xi, hh = Om*h
xi = sp.symbols('xi', real=True)
h = sp.Function('h')(t, x)             # hatted field
u = h / Om
gi = g.inv()
lhs = sq * (-sum(gi[i, i] * sp.diff(u, X[i])**2 for i in range(4)) - xi * R * u**2)
rhs = sqh * (-dot(h, h) - xi * Rh * h**2 + (6 * xi - 1) * W * h**2)
bdy = div_of([sqh * ghi[i, i] * sp.diff(Om, X[i]) / Om * h**2 for i in range(4)])
assert zero(lhs - rhs - bdy)
assert not zero((lhs - rhs - bdy + sqh * (6 * xi - 1) * W * h**2).subs(xi, 0))  # control

# W-hat depends on the metric, so it is not a prescribed function like vhat
tt = X[0]
bb, OO = sp.Function('bb', positive=True)(tt), sp.Function('OO', positive=True)(tt)
W_b = -(sp.diff(OO, tt, 2) + 3 * sp.diff(bb, tt) * sp.diff(OO, tt) / bb) / OO   # ghat = diag(-1, bb^2 ...)
assert not zero(W_b.subs(bb, sp.exp(tt)).doit() - W_b.subs(bb, 1).doit())

# Dirac operator: D_g(Om^-3/2 chi) = Om^-5/2 D_flat chi, conformally flat g
eta = sp.diag(-1, 1, 1, 1)
gf = Om**2 * eta
_, G = christoffel(gf, X)
s = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
Z, I2 = sp.zeros(2), sp.eye(2)
blk = lambda a, b, c, d: sp.Matrix(sp.BlockMatrix([[a, b], [c, d]]))
low = [blk(Z, I2, -I2, Z)] + [blk(Z, si, si, Z) for si in s]     # gamma^a
for a in range(4):
    for b in range(4):
        assert low[a] * low[b] + low[b] * low[a] == 2 * eta[a, b] * sp.eye(4)
chi = sp.Matrix([sp.Function('c%d' % i)(t, x, y, z) for i in range(4)])
psi = chi / Om**sp.Rational(3, 2)
out, bare = sp.zeros(4, 1), sp.zeros(4, 1)
for a in range(4):                      # tetrad e_a^mu = delta/Om, mu = a
    Gam = sp.zeros(4)
    for p in range(4):
        for q in range(4):
            # omega_mu^p_q = e^p_nu (d_mu e_q^nu + Gamma^nu_{mu lam} e_q^lam)
            w_pq = Om * (sp.diff(1 / Om, X[a]) * int(p == q) + G[p][a][q] / Om)
            Gam += sp.simplify(eta[p, p] * w_pq) * low[p] * low[q] / 4
    out += low[a] * (sp.diff(psi, X[a]) + Gam * psi) / Om
    bare += low[a] * sp.diff(psi, X[a]) / Om
target = sum((low[a] * sp.diff(chi, X[a]) for a in range(4)), sp.zeros(4, 1)) / Om**sp.Rational(5, 2)
assert all(zero(out[i] - target[i]) for i in range(4))
assert not all(zero(bare[i] - target[i]) for i in range(4))   # control: spin connection needed

# Minisuperspace FLRW: description S needs the kinetic term
eta_t = sp.symbols('eta')
M, rho = sp.symbols('M rho', positive=True)
n, b, phi = [sp.Function(s_, positive=True)(eta_t) for s_ in ('n', 'b', 'phi')]
d = lambda q: sp.diff(q, eta_t)
Om1 = phi / M
L_E = -3 * M**2 * (b * Om1) * d(b * Om1)**2 / (n * Om1) - n * rho / b     # radiation: N rho / a
L_S_full = -3 * phi**2 * b * d(b)**2 / n - 6 * phi * d(phi) * b**2 * d(b) / n - 3 * b**3 * d(phi)**2 / n - n * rho / b
assert zero(L_E - L_S_full)
L_S_nokin = L_S_full + 3 * b**3 * d(phi)**2 / n
assert not zero(L_E - L_S_nokin)


def lapse_eq(L_):
    return sp.simplify(sp.diff(L_, n).subs(n, 1).subs(b, 1).doit())


C = sp.sqrt(rho / 3)
assert zero(lapse_eq(L_S_full).subs(phi, C * eta_t).doit())   # phi = M a grows linearly
assert zero(lapse_eq(L_S_nokin) + rho)                        # requires rho = 0
print('PASS F01')
