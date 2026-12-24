"""R274 F03: laws. Exact checks."""
import sympy as sp
from common import rotations3

# Invariants of SO(3): no vector; symmetric 2-tensors proportional to 1.
a = sp.symbols("a0:3")
V = sp.Matrix(a)
J = rotations3()
assert sp.solve([e for A in J for e in A * V], a, dict=True) == [{a[0]: 0, a[1]: 0, a[2]: 0}]
s = sp.symbols("s0:6")
S = sp.Matrix([[s[0], s[1], s[2]], [s[1], s[3], s[4]], [s[2], s[4], s[5]]])
sol = sp.solve([e for A in J for e in (A * S - S * A)], s, dict=True)[0]
assert S.subs(sol) == S.subs(sol)[0, 0] * sp.eye(3)

# A uniform force is not invariant under rotations about any point.
assert any(A * sp.Matrix([1, 0, 0]) != sp.zeros(3, 1) for A in J)

# D=1: reflections about two points leave a periodic coupling; all points do not.
x, d = sp.symbols("x d", positive=True)
g = sp.cos(sp.pi * x / d)
for p in (0, d):
    assert sp.simplify(g.subs(x, 2 * p - x) - g) == 0
assert sp.simplify(g.subs(x, d - x) - g) != 0

# Varying wave speed: only an isotropic coefficient at each point, full rotations about no point.
X = sp.symbols("x y z")
c2 = 1 + X[0] ** 2
L = lambda u: c2 * sum(sp.diff(u, y, 2) for y in X)
Lz = lambda u: X[0] * sp.diff(u, X[1]) - X[1] * sp.diff(u, X[0])
Lx = lambda u: X[1] * sp.diff(u, X[2]) - X[2] * sp.diff(u, X[1])
u = sp.Function("u")(*X)
assert sp.simplify(L(Lx(u)) - Lx(L(u))) == 0
assert sp.simplify(L(Lz(u)) - Lz(L(u))) != 0
p = sp.symbols("p0:3")
eqs = []
for i, j in ((0, 1), (0, 2), (1, 2)):
    change = sp.expand((X[i] - p[i]) * sp.diff(c2, X[j]) - (X[j] - p[j]) * sp.diff(c2, X[i]))
    if change != 0:
        eqs += sp.Poly(change, *X).coeffs()
assert sp.solve(eqs, p, dict=True) == []

# Time: a time-dependent speed commutes with every rigid motion of space.
t = sp.symbols("t")
w = sp.Function("w")(t, *X)
M = lambda f: sp.diff(f, t, 2) - sp.exp(t) * sum(sp.diff(f, y, 2) for y in X)
for y in X:
    assert sp.simplify(M(sp.diff(w, y)) - sp.diff(M(w), y)) == 0
assert sp.simplify(M(Lz(w)) - Lz(M(w))) == 0
assert sp.simplify(M(sp.diff(w, t)) - sp.diff(M(w), t)) != 0
print("PASS R274 F03")
