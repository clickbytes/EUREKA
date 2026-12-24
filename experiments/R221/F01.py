"""R221/F01: exact checks of the symmetry route."""
import sympy as sp

u, v, K, ku, kv, t, h = sp.symbols("u v K ku kv t h", real=True)


def M(a, v_, k):
    """Boost on (x, t) with equal diagonals."""
    return a * sp.Matrix([[1, -v_], [-k * v_, 1]])


# Section 4: det = 1 fixes e, hence kappa.
a, e = sp.symbols("a e", positive=True)
es = sp.solve(a * (a - e * v) - 1, e)[0]
assert sp.simplify(es - a * ((1 - a**-2) / v**2) * v) == 0

# Section 5: equal diagonals of a product force one constant.
P12 = M(1, u, ku) * M(1, v, kv)
assert sp.factor(P12[0, 0] - P12[1, 1]) == u * v * (kv - ku) or sp.expand(P12[0, 0] - P12[1, 1] - u * v * (kv - ku)) == 0
assert sp.expand(P12[0, 0] - P12[1, 1]).subs({kv: 2, ku: 1, u: 1, v: 1}) != 0  # negative control

# Composition law and Lorentz factor identity for constant K.
w = (u + v) / (1 + K * u * v)
assert sp.simplify(M(1, u, K) * M(1, v, K) - (1 + K * u * v) * M(1, w, K)) == sp.zeros(2)
assert sp.simplify(1 - K * w**2 - (1 - K * u**2) * (1 - K * v**2) / (1 + K * u * v) ** 2) == 0

# Section 6: w(u,u) > u on 0 < u < 1/sqrt K (sample), difference has the stated factor.
assert sp.factor(2 * u / (1 + K * u**2) - u) == sp.factor(u * (1 - K * u**2) / (1 + K * u**2))

# Three dimensions: the invariant K|x|^2 - t^2 for a general direction (rational witness).
kk = sp.Rational(1, 4)
vv = sp.Matrix([sp.Rational(2, 7), sp.Rational(3, 7), sp.Rational(6, 7)]) * sp.Rational(6, 5)  # |v| = 6/5
g = 1 / sp.sqrt(1 - kk * vv.dot(vv))
assert g == sp.Rational(5, 4)
x = sp.Matrix(sp.symbols("x y z"))
tp = g * (t - kk * vv.dot(x))
xp = x + (g - 1) * vv.dot(x) / vv.dot(vv) * vv - g * vv * t
assert sp.expand(kk * xp.dot(xp) - tp**2 - (kk * x.dot(x) - t**2)) == 0

# Transverse factor: lambda even and lambda(v)lambda(-v)=1 give 1; -1 is excluded by sign.
lam = sp.symbols("lam", positive=True)
assert sp.solve(lam**2 - 1, lam) == [1]

# Resynchronized family: same physics, a != d, coefficient K' - h^2.
Kp = sp.symbols("Kp", positive=True)
S = sp.Matrix([[1, 0], [h, 1]])
M0 = sp.Matrix([[0, -1], [-Kp, 0]])
N = sp.expand(S * M0 * S.inv())
assert N == sp.Matrix([[h, -1], [h**2 - Kp, -h]])
assert sp.expand(N * N) == Kp * sp.eye(2)
print("ok F01")
