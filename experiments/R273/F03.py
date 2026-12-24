#!/usr/bin/env python
"""R273/F03: smoothness and structure premises. Exact algebra only."""
import sympy as sp

# A. FR02, velocity continuity: endpoint-fixing and fixed-point-free maps
a, d, e, v, c, w = sp.symbols('a d e v c w', nonzero=True)
img = lambda u: a * (u - v) / (d - e * u)      # image velocity under x'=a(x-vt), t'=d t-e x
sol = sp.solve([sp.numer(sp.together(img(c) - c)), sp.numer(sp.together(img(-c) + c))], [d, e], dict=True)
assert sol == [{d: a, e: a * v / c**2}]
# an orientation reversing Moebius map of (-1,1) has a fixed point inside
b = sp.Rational(1, 3)
rev = lambda u: -(u - b) / (1 - b * u)
roots = sp.solve(sp.numer(sp.together(rev(w) - w)), w)
assert any(-1 < r < 1 for r in roots)
# reflection: P L(v) P = L(-v) for the unimodular part
P = sp.diag(-1, 1)
def L(u):
    g = 1 / sp.sqrt(1 - u**2)
    return g * sp.Matrix([[1, -u], [-u, 1]])   # acts on (x, t), c=1
assert sp.simplify(P * L(v) * P - L(-v)) == sp.zeros(2)

# B. FR02, event continuity: the three-line step
s, al, alsn, aln = sp.symbols('s al alsn aln')
# (al(s), al(s n)) must lie on the line through (1, al(n))
assert sp.solve(sp.Matrix([[al, alsn], [1, aln]]).det(), alsn) == [al * aln]

# C. FR14: composition up to phase is a result
k1, k2, k3, mu = sp.symbols('k1 k2 k3 mu', real=True, nonzero=True)
kv = sp.Matrix([k1, k2, k3])
M = sp.Matrix(3, 3, sp.symbols('m0:9', real=True))
# second differences D_{q(w)} D_{q(v)} g = q(w).v must be symmetric: q(v)=M v with M symmetric
vv = sp.Matrix(sp.symbols('v1:4')); ww = sp.Matrix(sp.symbols('w1:4'))
cond = sp.expand(((M * ww).T * vv - (M * vv).T * ww)[0])
eqs = sp.Poly(cond, *vv, *ww).coeffs()
msol = sp.solve(eqs, M, dict=True)[0]
assert (M.subs(msol) - M.subs(msol).T) == sp.zeros(3)
# commuting with rotations about each axis forces a multiple of the identity
Rz = sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 1]])
Rx = sp.Matrix([[1, 0, 0], [0, 0, -1], [0, 1, 0]])
eqs = list(M * Rz - Rz * M) + list(M * Rx - Rx * M)
iso = M.subs(sp.solve(eqs, M, dict=True)[0])
assert iso == iso[0, 0] * sp.eye(3) or iso == iso[8] * sp.eye(3)
g = lambda u: (u.T * u)[0] / (2 * mu)
diff = sp.expand(g(kv) - g(kv - mu * vv) - (kv.T * vv)[0])
assert not diff.has(k1, k2, k3)                   # intertwining solved by k^2/2mu
g4 = lambda u: ((u.T * u)[0])**2                  # control: k^4 has no boost
assert sp.expand(g4(kv) - g4(kv - mu * vv) - (kv.T * vv)[0]).has(k1, k2, k3)

# D. FR21: the infinite-component field
n0, nx, p0, px = sp.symbols('n0 nx p0 px', real=True)
t, x = sp.symbols('t x', real=True)
W = sp.exp(-sp.I * (p0 * t - px * x))             # one momentum mode of W(z)
Wm = W.subs({t: -t, x: -x}, simultaneous=True)
# contravariant n=(n0,nx): n.d = n0 d_t + nx d_x, n.p = n0 p0 - nx px
lhs = sp.I * (n0 * sp.diff(W - Wm, t) + nx * sp.diff(W - Wm, x))
assert sp.simplify(lhs - (n0 * p0 - nx * px) * (W + Wm)) == 0
# n.p > 0 on the future hyperboloid: (n0 p0)^2 - (|n| |p|)^2 = 1 + |n|^2 + |p|^2 at m = 1
kn, kp = sp.symbols('kn kp', real=True)
assert sp.expand((1 + kn**2) * (1 + kp**2) - (kn * kp)**2) == 1 + kn**2 + kp**2
Q_ = sp.Rational
dot = lambda n_, p_: n_[0] * p_[0] - n_[1] * p_[1]
mom = (Q_(5, 3), Q_(4, 3))                                    # on the mass shell, m = 1
assert dot((Q_(5, 4), Q_(3, 4)), mom) > 0                     # n on the hyperboloid
assert dot((Q_(3, 4), Q_(5, 4)), mom) < 0                     # control: spacelike n can give n.p < 0

# E. FR12 strict invariance at K=0: event term -h T
T, T0, X, u, h = sp.symbols('T T0 X u h')
phi = -h * T
assert sp.diff(phi, X) == 0                         # space translations, momentum balance
assert phi.subs(T, T) == phi                         # Galilean boost keeps t
assert sp.expand(phi.subs(T, T + T0) - phi) == -h * T0   # constant shift only
assert sp.diff(phi, T) != 0                          # energy balance changes by h
# control at K>0: a boost mixes T and X, so the same term is not invariant
beta = sp.Rational(3, 5); gam = sp.Rational(5, 4)
assert sp.simplify(phi.subs(T, gam * (T - beta * X)) - phi) != 0
print('PASS R273/F03')
