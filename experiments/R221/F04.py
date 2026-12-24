"""R221/F04: removal controls, exact witnesses."""
import sympy as sp

b = sp.Rational(1, 2)  # Bogoslovsky exponent used as witness
x, t, y, a, c, l, s = sp.symbols("x t y a c l s", real=True)


def B(v, K=1):
    return sp.Matrix([[1, -v], [-K * v, 1]]) / sp.sqrt(1 - K * v**2)


# 1. Isotropy. Velocities chosen so that all roots are rational or cancel.
def L(v):
    return sp.sqrt(sp.sqrt((1 - v) / (1 + v))) * B(v)  # b = 1/2


u, v = sp.Rational(3, 5), sp.Rational(5, 13)
w = (u + v) / (1 + u * v)
zero = lambda M: all(abs(sp.N(e, 60)) < sp.Float("1e-50") and sp.simplify(sp.radsimp(e)) == 0 for e in M)
assert zero(L(u) * L(v) - L(w))
assert zero(L(u) * L(-u) - sp.eye(2))
P = sp.diag(-1, 1)
assert not zero(P * L(u) * P - L(-u))
# Finsler form (b = 1/2): ds^4 = (t^2-x^2-y^2)(t-x)^2 is invariant.
F2 = lambda T, X, Y: (T**2 - X**2 - Y**2) * (T - X) ** 2
M = L(u)
X1, T1 = M * sp.Matrix([x, t])
sig = sp.sqrt(sp.sqrt((1 - u) / (1 + u)))
assert sp.simplify(F2(T1, X1, sig * y) - sig**4 * sp.Rational((1 + u) / (1 - u)) * F2(t, x, y)) == 0
assert sp.simplify(sig**4 * (1 + u) / (1 - u)) == 1

# 2. Relativity: kappa(v) = 1 + eps v^2 with rational square roots (eps fixed per velocity).
kap = lambda v_, eps: 1 + eps * v_**2
eps, p, q = sp.symbols("eps p q")
N = lambda v_: sp.Matrix([[1, -v_], [-kap(v_, eps) * v_, 1]])
prod = N(p) * N(q)
assert sp.factor(prod[0, 0] - prod[1, 1] - eps * p * q * (q**2 - p**2)) == 0
assert prod[0, 0] != prod[1, 1]
rel = (q - p) / (1 - kap(p, eps) * p * q)  # S_q seen from S_p
assert sp.cancel((p + rel - q) / (p * rel * q) - kap(p, eps)) == 0
# Absolute simultaneity is only a resynchronization.
g = sp.Rational(5, 4)
vv = sp.Rational(3, 5)
xb, tb = g * (x - vv * t), g * (t - vv * x)
assert sp.expand(tb + vv * xb - t / g) == 0

# 4. de Sitter translation in Beltrami coordinates.
al = sp.symbols("al", real=True)
tr = lambda X, T, a_: ((X - a_) / (1 + a_ * X / l**2), T * sp.sqrt(1 + a_**2 / l**2) / (1 + a_ * X / l**2))
X_, T_ = tr(x, t, a)
inv = lambda X, T: 1 + (X**2 - T**2) / l**2  # c = 1
# W = l/sqrt(inv): the transformed point lies on the same hyperboloid.
lhs = inv(X_, T_)
rhs = inv(x, t) * (1 + a**2 / l**2) / (1 + a * x / l**2) ** 2
assert sp.simplify(lhs - rhs) == 0
# composition of two translations is a translation
a1, a2 = sp.symbols("a1 a2", positive=True)
X2 = sp.cancel(tr(tr(x, t, a1)[0], t, a2)[0])
a12 = (a1 + a2) / (1 - a1 * a2 / l**2)
assert sp.cancel(X2 - tr(x, t, a12)[0]) == 0
# not affine, flat limit
assert sp.simplify(sp.diff(X_, x, 2)) != 0
assert sp.limit(X_, l, sp.oo) == x - a and sp.limit(T_, l, sp.oo) == t
# 4b. Homogeneity witness with continuity only: rapidity law g = a + a^3 is not Einstein addition.
g_ = lambda q: q + q**3
assert g_(2) != 2 * g_(1)  # g is not additive, so w(u,u) is not the K = 1 law at u = tanh 1
z = sp.symbols("z")
ser = sp.series(sp.atanh(z) + sp.atanh(z) ** 3, z, 0, 7).removeO()
Kf = 3 * ser.coeff(z, 3)  # match artanh(sqrt(K) z)/sqrt(K) = z + K z^3/3 + K^2 z^5/5
assert Kf == 4 and ser.coeff(z, 5) != Kf**2 / sp.Integer(5)
# group, null-line matching and reflection of the two-sector formula, with f_eta abstract via g(s) = s
eta_, e2_ = sp.symbols("eta e2")
gi = sp.Function("gi")
gf = sp.Function("g")
f = lambda s_, e_: gi(gf(s_) - e_)
comp_ = f(f(x, e2_), eta_).subs(gf(gi(gf(x) - e2_)), gf(x) - e2_)
assert comp_ == f(x, eta_ + e2_)

# 4c. Radial conjugacy: phi Phi = B phi for a nonlinear witness Phi = psi^-1 B psi.
th, et = sp.symbols("theta et", real=True)
S_ = sp.symbols("S", positive=True)  # ray coordinates (s, theta)
rad = lambda s_, q: s_ * (1 + sp.tanh(q) ** 2)  # psi rescales along each ray
boost = lambda s_, q, e_: (s_, q - e_)
Phi = lambda t_, q, e_: (rad(t_, q) / (1 + sp.tanh(q - e_) ** 2), q - e_)  # (ray scale, rapidity)
sv = Phi(S_, th, th)[0]
sv_after = Phi(*Phi(S_, th, et), th - et)[0]
assert sp.simplify(sv - sv_after) == 0

# 5. Closed trip in the Bogoslovsky law.
bb, b1, b2 = sp.symbols("bb b1 b2")
r = lambda q: sp.sqrt(1 - q**2) * sp.exp(-bb * sp.atanh(q))
D = sp.series(r(z) - r(-z), z, 0, 5).removeO()
assert sp.simplify(D - (-2 * bb * z + bb * (1 - bb**2) * z**3 / 3)) == 0
delta = D.subs(z, b1) / b1 - D.subs(z, b2) / b2  # units L/c
assert sp.simplify(delta - bb * (1 - bb**2) * (b1**2 - b2**2) / 3) == 0
assert delta.subs(bb, 0) == 0
print("ok F04")
