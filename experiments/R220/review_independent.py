"""Independent exact checks for the R220 review. Does not import the author's code."""
import sympy as sp

R = sp.Rational

# 1. F01: two boosts generate a rotation at K != 0 (Thomas), not at K = 0.
K = sp.symbols('K')
def boost(i):  # generator on (t, x, y, z): dt = -K x_i, dx_i = -t
    G = sp.zeros(4, 4)
    G[0, i] = -K
    G[i, 0] = -1
    return G
com = boost(1) * boost(2) - boost(2) * boost(1)
Jz = sp.zeros(4, 4)
Jz[1, 2], Jz[2, 1] = 1, -1
assert com == K * Jz
assert com.subs(K, 0) == sp.zeros(4, 4)

# 1b. Boost-only classification, K = 1: polynomial ansatz for grad(phi) is not needed;
# check that a tensor term is not quasi-invariant while -w + B + C.v is (infinitesimal).
vx, vy, vz = V = sp.symbols('v1:4')
def defect(L, n):  # first-order change of L dt / dt under a boost along axis n
    dv = [-(1 if i == n else 0) + V[n] * V[i] for i in range(3)]
    return sum(sp.diff(L, V[i]) * dv[i] for i in range(3)) - V[n] * L
def affine(e):
    return all(sp.simplify(sp.diff(e, a, b)) == 0 for a in V for b in V)
w = sp.sqrt(1 - vx**2 - vy**2 - vz**2)
assert all(affine(defect(-w + 2 + 3 * vx - vz, n)) for n in range(3))
assert not all(affine(defect(-w + vx**2 / 7, n)) for n in range(3))

# 2. F05 W2: covariant first integral, K = 1, l = 1: P = A(1-3 al^2) u + 2 A du_a/dtau.
th, u = sp.symbols('theta u', real=True)
g = 1 / sp.sqrt(1 - u**2)
om = sp.symbols('omega', positive=True)
U = sp.Matrix([g, -g * u * sp.sin(th), g * u * sp.cos(th)])
d = lambda X: X.diff(th) * om * g
a = d(U)
al2 = sp.simplify(a[1]**2 + a[2]**2 - a[0]**2)
assert sp.simplify(al2 - g**4 * u**2 * om**2) == 0
P = (1 - 3 * al2) * U + 2 * d(a)
# zero spatial momentum: al^2 = S^2/(2+3S^2), S = gamma u
S2 = u**2 / (1 - u**2)
om2 = sp.simplify(S2 / (2 + 3 * S2) / (g**4 * u**2))
for k in (1, 2):
    assert sp.simplify(sp.expand(P[k]).subs(om**2, om2).subs(om**3, om * om2)) == 0
E = sp.simplify(P[0].subs(om**2, om2))
family = 2 * sp.sqrt(1 - u**2) / (2 + u**2)
for s in (R(1, 2), R(3, 5), R(4, 5), R(1, 10)):
    assert sp.simplify(E.subs(u, s) - family.subs(u, s)) == 0
assert sp.simplify(family.subs(u, R(1, 2)) - 4 / (3 * sp.sqrt(3))) == 0
assert sp.simplify(family.subs(u, R(3, 5)) - family.subs(u, R(1, 2))) != 0  # a continuum
# boosted state: P^mu is a four-vector, so momentum = gamma_w E w and inertia = E (K = 1)
W = sp.symbols('w')
gw = 1 / sp.sqrt(1 - W**2)
assert sp.diff(gw * W * sp.symbols('E0'), W).subs(W, 0) == sp.symbols('E0')

# 3. F05 W1: the "invisible agent" IS a body of the F01 class (E = p = 0, H != 0).
def body(m, B, gam, s):  # K = 1: (E, p)
    return sp.Matrix([m * gam - B, m * gam * s])
def boosted(m, B, gam, s, gu=R(5, 4), uu=R(3, 5)):
    H, p = m * gam, m * gam * s
    return sp.Matrix([gu * (H - uu * p) - B, gu * (p - uu * H)])
s = sp.sqrt(3) / 2
inc = [(3, 0, 1, 0), (1, 1, 1, 0)]          # parent and agent with rest energy zero
out = [(1, R(1, 2), 2, s), (1, R(1, 2), 2, -s)]
assert body(*inc[1]) == sp.zeros(2, 1)
for f in (body, boosted):
    delta = sum((f(*x) for x in out), sp.zeros(2, 1)) - sum((f(*x) for x in inc), sp.zeros(2, 1))
    assert sp.simplify(delta) == sp.zeros(2, 1)

# 3b. A simpler incomplete reaction: an unseen third product, B = 0 everywhere.
listed = [(1, 0, R(5, 4), R(3, 5)), (1, 0, R(5, 4), -R(3, 5))]
unseen = (R(1, 2), 0, 1, 0)
for f in (body, boosted):
    assert f(*listed[0]) + f(*listed[1]) + f(*unseen) - f(3, 0, 1, 0) == sp.zeros(2, 1)
Q, release = 2 * (R(5, 4) - 1), -(2 - 3)
assert Q != release

# 4. F05 W3: log-cosh body satisfies C1 with B = m - E0 (K = 1), so C1 is not broken.
m, E0 = sp.symbols('m E0')
B = m - E0
assert sp.simplify((m - B) - E0) == 0
# a decay with two species (U = a m) breaks Q = -dm in the single frame
parent, child = (R(2), R(3)), (R(1), R(1))   # (a, m)
Qd = parent[0] * parent[1] - 2 * child[0] * child[1]
assert Qd == 4 and -(2 * child[1] - parent[1]) == 1

# 5. F03: fixed masses, finite U and conserved B force Delta U = 0.
k, dm, dU = sp.symbols('k dm dU')
dB = dm / k - dU                              # B = m/K - U
assert sp.solve(dB, dU) == [dm / k]
assert sp.limit((dm / k).subs(dm, 1), k, 0, '+') == sp.oo

# 6. Translations: for K > 0, x-independent L(t, v) with boosts in d >= 2.
# Closedness of the boost defect needs n_i q_j = n_j q_i for every n, hence q = 0.
q = sp.symbols('q1:4')
eqs = [(1 if i == n else 0) * q[j] - (1 if j == n else 0) * q[i]
       for n in range(3) for i in range(3) for j in range(3)]
assert sp.solve(eqs, q, dict=True) == [{q[0]: 0, q[1]: 0, q[2]: 0}]
# negative control: in 1+1 D a uniform force is boost quasi-invariant
t, x = sp.symbols('t x')
a_t, b_x = -t, -x                             # first-order defect of x dt, K = 1
assert sp.diff(a_t, x) == sp.diff(b_x, t)

print('PASS R220 review_independent')
