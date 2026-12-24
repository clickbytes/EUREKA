"""R224 independent review checks. Exact symbolic identities only."""
import sympy as sp

# 1. F01 derived independently: L = -A(N) sqrt(N^2 - K v^2); weight per inertia.
K, v, u, x = sp.symbols("K v u x", positive=True)
N = sp.Function("N", positive=True)(x)
s = sp.Symbol("s")
L = -(N**s) * sp.sqrt(N**2 - K * v**2)          # A ∝ N^s, so dlnA/dlnN = s
inertia = sp.diff(L, v, 2).subs(v, 0)            # K A / N
force = sp.diff(L, x).subs(v, 0)
acc = sp.simplify(force / inertia)
assert sp.simplify(acc + (1 + s) * N * N.diff(x) / K) == 0

# 2. Pointwise quasi-invariance (1D): Delta_u(v) must be affine in v at fixed x.
A, B, C, mu = sp.symbols("A B C mu")
vp = (v - u) / (1 - K * u * v)
gam = 1 / sp.sqrt(1 - K * u**2)


def delta2(L_of_v):
    """second v-derivative of Delta_u at a rational sample point"""
    D = L_of_v(vp) * gam * (1 - K * u * v) - L_of_v(v)
    return sp.N(sp.diff(D, v, 2).subs({K: 1, u: sp.Rational(3, 5), v: sp.Rational(1, 7), A: 2, B: 5, C: 7, mu: 1}), 40)


assert abs(delta2(lambda w: -A * sp.sqrt(1 - K * w**2) + B + C * w)) < 1e-30   # B(x), C(x) survive
assert abs(delta2(lambda w: -A * sp.sqrt(1 - K * w**2) + mu * w**2 / 2)) > 1e-3  # control: C1 excluded

# 3. Momentum conservation + universal free fall => factorized, active = G * inertial.
b1, b2, b3, m1, m2, m3 = sp.symbols("b1 b2 b3 m1 m2 m3", positive=True)
sol = sp.solve([b1 * m2 - b2 * m1, b1 * m3 - b3 * m1], [b2, b3], dict=True)[0]
assert sp.simplify(sol[b2] / m2 - b1 / m1) == 0 and sp.simplify(sol[b3] / m3 - b1 / m1) == 0

# 4. Symmetric non-factorized G: with one fixed reference body t, m_a/m_p = 1 for every X.
ax, at = sp.symbols("alpha_X alpha_t")
G = lambda p, q: 1 + p * q
assert sp.simplify(G(ax, at) / G(at, ax)) == 1
assert sp.simplify(G(ax, at) - G(ax, 0)) != 0    # but each mass depends on the reference

# 5. Same straight geodesics, different cones: Minkowski and the Beltrami metric (2D).
t, y, k = sp.symbols("t y k")
X = [t, y]
eta = sp.diag(-1, 1)
low = eta * sp.Matrix(X)
S = 1 + k * (sp.Matrix(X).T * eta * sp.Matrix(X))[0]
g = eta / S - k * low * low.T / S**2
gi = g.inv()
Gam = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
             for d in range(2)) / 2 for c in range(2)] for b in range(2)] for a in range(2)]
V = sp.symbols("vt vy")
acc = [sum(Gam[a][b][c] * V[b] * V[c] for b in range(2) for c in range(2)) for a in range(2)]
assert sp.factor(sp.together(acc[0] * V[1] - acc[1] * V[0])) == 0      # acceleration parallel to V
null = (sp.Matrix(V).T * g * sp.Matrix(V))[0].subs({V[0]: 1, V[1]: 1, t: 0, y: sp.Rational(1, 2), k: 1})
assert sp.simplify(null) != 0                                          # flat null vector is not null here
ratio = [sp.simplify(g[i, i].subs({t: 0, y: sp.Rational(1, 2), k: 1}) / eta[i, i]) for i in range(2)]
assert ratio[0] != ratio[1]                                            # not conformal

# 6. Published numbers as quoted (arithmetic only).
R = sp.Rational
eta_max = R(15, 10) + 2 * sp.sqrt(R(23, 10)**2 + R(15, 10)**2)          # 1e-15
assert R(699, 100) < sp.N(eta_max) < R(700, 100)
kappa = R(7, 10**8) / R(952, 1000) + 2 * R(45, 10**8) / R(952, 1000)
assert R(10, 10**7) < kappa < R(11, 10**7)
print("PASS R224 review")
