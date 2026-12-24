"""R221 independent review: exact checks behind the findings in review.md."""
import sympy as sp

x, t, K = sp.symbols("x t K", real=True)
u, v, b, h = sp.symbols("u v b h", real=True)
p, q = sp.symbols("p q", real=True)


def M(v_, k):
    return sp.Matrix([[1, -v_], [-k * v_, 1]])


def B(v_, k):
    return M(v_, k) / sp.sqrt(1 - k * v_**2)


P = sp.diag(-1, 1)
I = sp.eye(2)
eta = sp.diag(1, -1)  # acts on (x, t) with c = 1
zero = lambda m: m.applyfunc(sp.simplify) == sp.zeros(*m.shape)

# 0. Own derivation: det = 1 and equal diagonals of a product.
a_, k1, k2 = sp.symbols("a k1 k2")
assert sp.expand((M(u, k1) * M(v, k2))[0, 0] - (M(u, k1) * M(v, k2))[1, 1]) == sp.expand(u * v * (k2 - k1))

# 1. Premise U. Without U, dilations pass composition, inverses and reflection.
lam, mu_ = sp.Integer(2), sp.Integer(3)
assert zero(P * (lam * B(sp.Rational(3, 5), 1)) * P - lam * B(-sp.Rational(3, 5), 1))
assert lam * mu_ * I != I  # two distinct changes with v = 0
# Without U, K < 0 is globally closed: SO(2). The half turn has v = 0 and is not 1.
R = lambda th: sp.Matrix([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]])
assert R(sp.pi) == -I and R(sp.pi)[0, 1] == 0 and R(sp.pi) != I
# One map per v in all of R: inverses and reflection hold, composition does not.
r = lambda s: B(s, -1)
assert zero(r(u).inv() - r(-u)) and zero(P * r(u) * P - r(-u))
assert zero(r(2) * r(2) + r(sp.Rational(-4, 3)))  # product is minus a member

# 2. Homogeneity control. de Sitter boosts at the origin are linear (H holds on F).
X, T, W, l, eta_ = sp.symbols("X T W l eta", positive=True)
Xb = sp.cosh(eta_) * X - sp.sinh(eta_) * T
assert sp.simplify(l * Xb / W - (sp.cosh(eta_) * (l * X / W) - sp.sinh(eta_) * (l * T / W))) == 0
# A global conjugate breaks H for the boosts and keeps U, P and the group law.
phi = lambda Z: Z * sp.sqrt(1 + Z[1] ** 2)


def phinv(Y):
    s2 = (sp.sqrt(1 + 4 * Y[1] ** 2) - 1) / 2
    return Y / sp.sqrt(1 + s2)


F = lambda s, Z: phinv(B(s, 1) * phi(Z))
val = lambda m: [sp.N(e, 50) for e in m]
close = lambda m, n: all(abs(i - j) < 1e-40 for i, j in zip(val(m), val(n)))
s1, s2_ = sp.Rational(3, 5), sp.Rational(5, 13)
w12 = (s1 + s2_) / (1 + s1 * s2_)
Z = sp.Matrix([sp.Rational(1, 3), sp.Rational(5, 4)])
assert close(F(s1, F(s2_, Z)), F(w12, Z))  # group law
assert close(F(s1, sp.Matrix([s1 * 2, 2]))[:1, :], sp.Matrix([0]))  # origin of S' on x = vt
assert close(P * F(s1, P * Z), F(-s1, Z))  # reflection
assert not close(F(s1, 2 * Z), 2 * F(s1, Z))  # not linear (negative control)

# 3. Bogoslovsky and synchronization. First-order clock term is an exact differential:
# dtau/dt = 1 - b*beta, so slow transport sets t' = t - b x (h = b).
beta = sp.symbols("beta")
rate = (1 - beta**2) ** ((1 - b) / 2) * (1 - beta) ** b
assert sp.simplify(rate.series(beta, 0, 2).removeO() - (1 - b * beta)) == 0
# With those clocks the three-velocity formula is no longer constant.
Fm = lambda a1, a2, a3: (a1 + a2 - a3) / (a1 * a2 * a3)
re = lambda z: z / (1 - h * z)
w = (u + v) / (1 + K * u * v)
Kt = Fm(re(u), re(v), re(w))
assert sp.cancel(Kt - (K - 2 * h / re(w) - h**2)) == 0
assert sp.cancel(sp.diff(Kt.subs({K: 1, h: sp.Rational(1, 10)}), u)) != 0

# 4. The preferred-frame law is a Lorentz boost, a resynchronization and new units.
g, a, kap = sp.symbols("g a kap", positive=True)
g2 = 1 / (1 - K * v**2)  # gamma^2
a2 = 1 / (1 - kap * v**2)  # a^2
hv = v * (K - kap) / (1 - kap * v**2)
mu = a / g
S = sp.Matrix([[mu, 0], [hv / mu, 1 / mu]])  # t -> (t + h x)/mu, x -> mu x
new = S * (g * M(v, K))
target = a * M(v, kap)
sub = {a: sp.sqrt(a2), g: sp.sqrt(g2)}
for e in (new - target):
    n = e.subs(sub).subs({K: sp.Rational(1, 2), kap: sp.Rational(3, 4), v: sp.Rational(1, 3)})
    assert sp.simplify(n) == 0
# The triple value kappa(p) changes when S_p resets its clocks.
kp = sp.symbols("kp")
rel = (q - p) / (1 - kp * p * q)
assert sp.cancel(Fm(p, rel, q) - kp) == 0
assert sp.cancel(Fm(p, re(rel), q) - kp) != 0

# 5. Dilation. A group with one map per velocity keeps the cone and has sigma != 1.
e1, e2, k = sp.symbols("e1 e2 k", real=True)
L = lambda e: sp.exp(k * e) * sp.Matrix([[sp.cosh(e), -sp.sinh(e)], [-sp.sinh(e), sp.cosh(e)]])
assert (L(e1) * L(e2) - L(e1 + e2)).applyfunc(lambda z: sp.simplify(z.rewrite(sp.exp))) == sp.zeros(2)
assert sp.simplify(L(e1).T * eta * L(e1) - sp.exp(2 * k * e1) * eta) == sp.zeros(2)
# It fails reflection. One metric g = eta in both charts forces sigma = 1.
assert sp.simplify((P * L(e1) * P - L(-e1))[0, 0]) != 0
sig = sp.symbols("sig", positive=True)
assert sp.solve(sig**2 - 1, sig) == [1]

# 6. Premise T must mean "keeps the future cone", on (ct, x).
Lx = sp.Matrix([[1, 2], [2, 1]])
et = sp.diag(-1, 1)
assert Lx.T * et * Lx == -3 * et
assert (Lx * sp.Matrix([1, 0]))[0] > 0 and (Lx * sp.Matrix([1, -1]))[0] < 0

# 7. Rotation by pi about x commutes with the O(2) stabiliser and has v = 0.
Rpi = sp.diag(1, 1, -1, -1)  # (t, x, y, z)
c, s = sp.Rational(3, 5), sp.Rational(4, 5)
Rx = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, c, -s], [0, 0, s, c]])
my = sp.diag(1, 1, -1, 1)
assert Rpi * Rx == Rx * Rpi and Rpi * my == my * Rpi and Rpi != sp.eye(4)

# Second round (2026-12-24).
# 8. Continuity-only group, c = 1, g = artanh + artanh^3, at 60 digits.
import mpmath as mp

mp.mp.dps = 60
# a + a^3 = y by the real cubic root (Cardano).
cbrt = lambda y: mp.sign(y) * mp.cbrt(abs(y))


def ginv_a(y):
    d = mp.sqrt(y**2 / 4 + mp.mpf(1) / 27)
    return cbrt(y / 2 + d) + cbrt(y / 2 - d)


g_ = lambda s: mp.atanh(s) + mp.atanh(s) ** 3
f = lambda e, s: s if abs(s) == 1 else mp.tanh(ginv_a(g_(s) - e))


def Phi(e, Z):  # Z = (t, x)
    t_, x_ = Z
    if t_ == 0 and x_ == 0:
        return (t_, x_)
    if abs(x_) <= abs(t_):
        return (t_, t_ * f(e, x_ / t_))
    return (x_ * f(e, t_ / x_), x_)


near = lambda A, C: all(abs(i - j) < mp.mpf("1e-30") for i, j in zip(A, C))
mirror = lambda Z: (Z[0], -Z[1])
e1_, e2n = mp.mpf(2) / 3, -mp.mpf(5) / 4
for Z0 in [(3, 1), (-3, 2), (1, 4), (0, 2), (2, 2)]:
    Z0 = tuple(map(mp.mpf, Z0))
    assert near(Phi(e1_, Phi(e2n, Z0)), Phi(e1_ + e2n, Z0))  # group law
    assert near(mirror(Phi(e1_, mirror(Z0))), Phi(-e1_, Z0))  # reflection
v0 = mp.mpf(1) / 2
assert near(Phi(g_(v0), (2, 2 * v0)), (2, 0))  # origin of the new frame on x = vt
assert not near(Phi(e1_, (mp.mpf(3), mp.mpf(4))), [a_ + b_ for a_, b_ in zip(Phi(e1_, (mp.mpf(3), 0)), Phi(e1_, (0, mp.mpf(4))))])  # not additive
w_ = -f(2 * g_(v0), 0)  # w(v0, v0) = g^-1(2 g(v0))
assert abs(g_(w_) - 2 * g_(v0)) < mp.mpf("1e-30")
assert abs(w_ - 2 * v0 / (1 + 4 * v0**2)) > mp.mpf("1e-3")  # not the K = 4 law fixed by small v

# 9. Closed trip. tau in units L/c; the mirrored trip flips both directions.
R_ = sp.Rational
z, b1, b2 = sp.symbols("z b1 b2")
rate_ = lambda s: sp.sqrt(1 - s**2) * sp.exp(-b * sp.atanh(s))
D = sp.series(rate_(z) - rate_(-z), z, 0, 5).removeO()
assert sp.simplify(D - (-2 * b * z + b * (1 - b**2) * z**3 / 3)) == 0
assert sp.simplify(D.subs(z, b1) / b1 - D.subs(z, b2) / b2 - b * (1 - b**2) * (b1**2 - b2**2) / 3) == 0
exact = lambda bb, s1_, s2x: (rate_(s1_) / s1_ + rate_(-s2x) / s2x - rate_(-s1_) / s1_ - rate_(s2x) / s2x).subs(b, bb)
assert abs(sp.N(exact(1, R_(3, 5), R_(1, 5)), 40)) < 1e-30  # factor (1 - b^2)
assert abs(sp.N(exact(R_(1, 2), R_(1, 5), R_(1, 5)), 40)) < 1e-30  # equal speeds
small = sp.N(exact(R_(1, 10), R_(1, 100), R_(1, 200)), 40)
lead = sp.N(R_(1, 10) * (1 - R_(1, 100)) * (R_(1, 10**4) - R_(1, 4 * 10**4)) / 3, 40)
assert abs(small / lead - 1) < 1e-3

print("PASS R221 independent review")
