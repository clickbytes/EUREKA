"""Independent checks for the R239 review. Does not import the author's helpers.

Signature (-,+,+,+). Exact only.
"""
import itertools
import sympy as sp


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


# 1. Cubic couplings from on-shell three-point gauge invariance (no jet space).
# Vertex c_abc A^a_m A^b_n d^m A^{c n}. Kinematics: k_i^2 = 0, sum k = 0, e_i.k_i = 0.
N = 3
R = range(N)
c = {t: sp.Symbol("c%d%d%d" % t) for t in itertools.product(R, R, R)}
e12, e13, e23, x1, x2, x3 = sp.symbols("e12 e13 e23 x1 x2 x3")
ee = {(1, 2): e12, (1, 3): e13, (2, 3): e23}
ek = {(1, 2): x1, (1, 3): -x1, (2, 3): x2, (2, 1): -x2, (3, 1): x3, (3, 2): -x3}


def amp(labels, gauge=None):
    """Three-point amplitude; leg `gauge` has e replaced by k."""
    def dot_ee(i, j):
        if gauge == i:
            return ek[j, i]
        if gauge == j:
            return ek[i, j]
        return ee[tuple(sorted((i, j)))]

    def dot_ek(i, j):
        if gauge == i:
            return 0  # k_i.k_j = 0
        return ek[i, j]

    return sum(c[labels[p - 1], labels[q - 1], labels[r - 1]] * dot_ee(q, r) * dot_ek(p, r)
               for p, q, r in itertools.permutations((1, 2, 3)))


eqs = []
for labels in itertools.product(R, R, R):
    for leg in (1, 2, 3):
        expr = sp.expand(amp(labels, leg))
        if expr != 0:
            eqs += sp.Poly(expr, e12, e13, e23, x1, x2, x3).coeffs()
sol = sp.solve(eqs, list(c.values()), dict=True)[0]
C = {t: sp.sympify(v).subs(sol) for t, v in c.items()}
# On shell the part of c symmetric in (b,c) is a divergence term, so only X = c_abc - c_acb is visible.
X = {(a, b, d): sp.expand(C[a, b, d] - C[a, d, b]) for a, b, d in c}
check(all(X[a, b, d] == -X[b, a, d] == -X[a, d, b] for a, b, d in c), "total antisymmetry")
check(len(set().union(*[v.free_symbols for v in X.values()]) ) >= 1 and X[0, 1, 2] != 0, "a coupling survives for N=3")
check(all(X[a, b, d] == 0 for a, b, d in c if len({a, b, d}) < 3), "none with a repeated field")

# 2. Jacobi obstruction for f = e123 + e145 (indices 0..4), my own Euler expression.
n = 5
eta = [-1, 1, 1, 1]
f = {}
for idx in ((0, 1, 2), (0, 3, 4)):
    for p in itertools.permutations(range(3)):
        s = sp.combinatorics.Permutation(list(p)).signature()
        f[tuple(idx[i] for i in p)] = s
g = lambda a, b, d: f.get((a, b, d), 0)
Jac = {(a, b, cc, d): sum(g(a, b, x) * g(x, cc, d) + g(a, cc, x) * g(x, d, b) + g(a, d, x) * g(x, b, cc)
                          for x in range(n))
       for a, b, cc, d in itertools.product(range(n), repeat=4)}
check(any(Jac.values()), "control tensor violates Jacobi")
for k in Jac:
    a, b, cc, d = k
    check(Jac[k] == -Jac[b, a, cc, d] and Jac[k] == -Jac[a, b, d, cc], "Jacobiator antisymmetric")
e, b, cc, d = next(k for k, v in Jac.items() if v)
val = {(cc, 2): 1}           # A^cc_y
der = {(b, 1, 1): 1}         # d_x A^b_x
A = lambda a, m: val.get((a, m), 0)
dA = lambda a, m, nu: der.get((a, m, nu), 0)
# Phi_d = J_{abcd} d_m A^a_n A^{b m} A^{c n}; Euler expression for A^e_rho
out = []
for rho in range(4):
    E = 0
    for a, bb, c2 in itertools.product(range(n), repeat=3):
        J = Jac[a, bb, c2, d]
        if not J:
            continue
        if bb == e:
            E += J * eta[rho] * sum(eta[nu] * dA(a, rho, nu) * A(c2, nu) for nu in range(4))
        if c2 == e:
            E += J * eta[rho] * sum(eta[m] * dA(a, m, rho) * A(bb, m) for m in range(4))
        if a == e:
            E -= J * eta[rho] * sum(eta[m] * (dA(bb, m, m) * A(c2, rho) + A(bb, m) * dA(c2, m, rho))
                                    for m in range(4))
    out.append(E)
check(out[2] != 0 and out[0] == out[1] == out[3] == 0, "jet obstruction")

# 3. Model B: principal symbol of the longitudinal modes, A^a = k chi^a.
kap, w, kx, ky, kz, ph = sp.symbols("kappa omega k_x k_y k_z phi", real=True)
G = sp.diag(*eta)
U = [sp.Matrix(sp.symbols("u0:4")), sp.Matrix(sp.symbols("v0:4"))]   # A^a_mu
dot = lambda p, q: (p.T * G * q)[0]
V = kap / 2 * (dot(U[0], U[0]) * dot(U[1], U[1]) - dot(U[0], U[1])**2)
kup = G * sp.Matrix([-w, kx, ky, kz])
H = sp.Matrix(2, 2, lambda i, j: sum(kup[m] * kup[m2] * sp.diff(V, U[i][m], U[j][m2])
                                     for m in range(4) for m2 in range(4)))


def symbol(a1, a2):
    sub = dict(zip(U[0], a1))
    sub.update(zip(U[1], a2))
    return sp.factor(H.subs(sub).det())


# A_mu = (A_0, a). Spacelike plane (A_0 = 0): real frequencies.
space = symbol((0, 1, 0, 0), (0, 0, 1, 0))
k2 = -w**2 + kx**2 + ky**2 + kz**2
check(sp.expand(space - kap**2 * k2 * (kz**2 - w**2)) == 0, "spacelike background: k^2 and w^2 = k_z^2")
# Timelike plane (|A_0| > |a_1|): complex frequencies, not hyperbolic.
timel = symbol((ph, 1, 0, 0), (0, 0, 1, 0))
perp = (w + ph * kx)**2 + (ph**2 - 1) * kz**2
alt = (w - ph * kx)**2 + (ph**2 - 1) * kz**2
ratios = [sp.factor(timel / (kap**2 * k2 * p)) for p in (perp, alt)]
check(any(r.free_symbols <= {ph} and r != 0 for r in ratios), "timelike factorisation")
z = sp.Symbol("z")
roots = sp.solve((perp if ratios[0].free_symbols <= {ph} else alt).subs({ph: 2, kx: 0, kz: 1, w: z}), z)
check(len(roots) == 2 and all(sp.im(r) != 0 for r in roots), "complex frequencies")

# 4. Model B near the vacuum: the energy of small data does not tend to zero.
eps = sp.symbols("epsilon", positive=True)
a1 = eps * sp.Matrix([1, 0, 0])
a2 = eps * sp.Matrix([0, 1, 0])
M = sp.Matrix([[a2.dot(a2), -a1.dot(a2)], [-a1.dot(a2), a1.dot(a1)]])
div_pi = eps * sp.Matrix([1, 0])
phi = M.inv() * div_pi / kap
check(sp.simplify(phi[0] * eps - 1 / kap) == 0, "phi ~ 1/eps")
check(sp.simplify(kap / 2 * (phi.T * M * phi)[0]) == 1 / (2 * kap), "energy density stays 1/(2 kappa)")

# 5. aff(1) with the unit metric: the Gauss functions close (Jacobi holds), H is not invariant.
ad = [sp.Matrix([[0, 0], [0, 1]]), sp.Matrix([[0, 0], [-1, 0]])]   # [e0,e1]=e1
check(ad[0] * ad[1] - ad[1] * ad[0] == ad[1], "adjoint representation closes")
co = [-m.T for m in ad]
check(co[0] * co[1] - co[1] * co[0] == co[1], "coadjoint representation closes")
B = sp.Matrix(sp.symbols("B0 B1"))
P = sp.Matrix(sp.symbols("P0 P1"))
var = [sp.expand((B.T * ad[i] * B)[0] + (P.T * co[i] * P)[0]) for i in range(2)]
check(var[0] == B[1]**2 - P[1]**2 and all(v != 0 for v in var), "secondary constraints")
# Second round (2026-12-24).
# 6. Model A with f = e123 + e145 on homogeneous states: all Gauss brackets vanish at the
# vacuum, but not on every state with G = 0. So the constraint rank jumps there.
q = sp.Matrix(n, 1, sp.symbols("q0:5"))   # one spatial component of a^a
p_ = sp.Matrix(n, 1, sp.symbols("p0:5"))  # and of pi^a
Gs = [sum(g(a, b, x) * p_[b] * q[x] for b in range(n) for x in range(n)) for a in range(n)]
pb = lambda F, K: sum(sp.diff(F, q[i]) * sp.diff(K, p_[i]) - sp.diff(F, p_[i]) * sp.diff(K, q[i])
                      for i in range(n))
Mb = sp.Matrix(n, n, lambda i, j: sp.expand(pb(Gs[i], Gs[j])))
pt = {s_: 0 for s_ in list(q) + list(p_)}
check(Mb.subs(pt).rank() == 0, "vacuum rank")
t = sp.Symbol("t", positive=True)
pt.update({p_[1]: t, q[3]: t})
check(all(Gi.subs(pt) == 0 for Gi in Gs), "state on the constraint surface")
check(Mb.subs(pt).rank() > 0, "rank jumps at any small amplitude")

# 7. The source current written in F01, checked with plain functions.
X = sp.symbols("t x y z")
Af = [[sp.Function("A%d%d" % (a, m))(*X) for m in range(4)] for a in range(2)]  # index down
d_ = lambda h, m: sp.diff(h, X[m])
up = lambda m: eta[m]
divA = [sum(up(m) * d_(Af[a][m], m) for m in range(4)) for a in range(2)]


def current(xc, yc, r):  # J^r for one equation index, index up
    out = 0
    for b, c2 in itertools.product(range(2), repeat=2):
        out += xc[b][c2] * up(r) * (sum(up(nu) * Af[b][nu] * d_(Af[c2][nu], r) for nu in range(4))
                                    + divA[b] * Af[c2][r])
        out += yc[b][c2] * up(r) * (sum(up(m) * Af[b][m] * d_(Af[c2][r], m) for m in range(4))
                                    + divA[b] * Af[c2][r])
    return out


maxw = [[up(nu) * sum(up(m) * d_(d_(Af[a][nu], m) - d_(Af[a][m], nu), m) for m in range(4))
         for nu in range(4)] for a in range(2)]  # d_m F^{a m nu}
anti = [[0, 1], [-1, 0]]
zero = [[0, 0], [0, 0]]
div = lambda xc, yc: sp.expand(sum(d_(current(xc, yc, r), r) for r in range(4)))
on_eq = sum(anti[b][c2] * Af[b][nu] * maxw[c2][nu]
            for b, c2 in itertools.product(range(2), repeat=2) for nu in range(4))
check(sp.expand(div(anti, zero) - on_eq) == 0, "x current vanishes on free solutions")
check(div(zero, anti) == 0, "y current is identically conserved")
check(div(zero, [[0, 1], [1, 0]]) != 0, "control: symmetric y is not conserved")
print("PASS R239 review")
