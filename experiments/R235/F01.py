"""R235 F01: conserved local densities."""
import sympy as sp

a, b, s = sp.symbols("a b s", nonnegative=True)

# Affine g satisfies the pair equation; a quartic-in-amplitude g does not.
c, f0 = sp.symbols("c f0")
g = lambda x: c * x + f0
assert sp.expand(g(a) + g(b) - g(a + b) - g(0)) == 0
q = lambda x: x**2
assert sp.expand(q(a) + q(b) - q(a + b) - q(0)) == -2 * a * b  # negative control

# Offset family: normalized and conserved on every state, not Born.
R = sp.Rational
states = [(R(1), 0, 0), (R(1, 2), R(1, 3), R(1, 6)), (R(1, 3),) * 3, (0, R(3, 4), R(1, 4))]
N = 3
for off in (R(0), R(1, 7), R(1, 3), R(1, 2)):
    for st in states:
        p = [(1 - N * off) * x + off for x in st]
        assert sum(p) == 1 and min(p) >= 0
assert [(1 - N * R(1, 3)) * x + R(1, 3) for x in states[0]] == [R(1, 3)] * 3
assert min((1 - N * R(3, 5)) * x + R(3, 5) for x in states[0]) < 0  # beyond 1/(N-1)

# Two sites: a non-quadratic rule.
h = lambda x: 3 * x**2 - 2 * x**3
assert sp.expand(h(s) + h(1 - s) - 1) == 0 and h(0) == 0 and h(1) == 1
assert sp.factor(sp.diff(h(s), s)) == -6 * s * (s - 1)
assert h(R(1, 4)) != R(1, 4)
# The same h fails on three sites (negative control).
assert sum(h(R(1, 3)) for _ in range(3)) == R(7, 9)

# Normalized p=4: total is 1 on every state, not a local density.
p4 = lambda st: [x**2 / sum(y**2 for y in st) for x in st]
for st in states:
    assert sum(p4(st)) == 1
s1, s2 = (R(1, 2), R(1, 2), 0), (R(1, 2), R(1, 4), R(1, 4))
assert p4(s1)[0] != p4(s2)[0]

# Real rotations without phases conserve alpha x^2 + beta y^2.
t = sp.symbols("t", real=True)
x1, x2, y1, y2, al, be = sp.symbols("x1 x2 y1 y2 alpha beta", real=True)
co, si = sp.cos(t), sp.sin(t)
rot = lambda u, v: (co * u - si * v, si * u + co * v)
X, Y = rot(x1, x2), rot(y1, y2)
tot = al * (X[0]**2 + X[1]**2) + be * (Y[0]**2 + Y[1]**2)
assert sp.simplify(tot - al * (x1**2 + x2**2) - be * (y1**2 + y2**2)) == 0
cross = X[0] * Y[0] + X[1] * Y[1]
assert sp.simplify(cross - x1 * y1 - x2 * y2) == 0
# A phase i on the first site breaks it unless alpha = beta.
assert sp.expand((al * y1**2 + be * x1**2) - (al * x1**2 + be * y1**2)) != 0

# Restricted state set: non-Born values on one orbit.
vals = {R(1, 2): R(6, 10), R(1, 3): R(3, 10), R(1, 6): R(1, 10)}
assert sum(vals.values()) == 1 and vals[R(1, 2)] != R(1, 2)
# One density on two sizes: padding with zeros forces f(0)=0.
N_, M_ = sp.symbols("N M", integer=True, positive=True)
assert sp.solve(sp.Eq(1 + (M_ - N_) * f0, 1), f0) == [0]
assert sum((1 - 3 * R(1, 3)) * x + R(1, 3) for x in (R(1), 0, 0, 0)) != 1  # the N=3 uniform rule on 4 sites
print("PASS F01")
