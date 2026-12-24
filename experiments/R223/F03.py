"""R223/F03: rank criterion, countermodels and Manley-Rowe, exact."""
import sympy as sp


def solutions(configs, N):
    """configs: list of [(species, n, k)], return nullity of M after checking phase matching."""
    rows = []
    for c in configs:
        dim = len(c[0][2])
        block = sp.zeros(dim, N)
        for i, n, kv in c:
            block[:, i] += n * sp.Matrix(kv)
        assert block * sp.ones(N, 1) == sp.zeros(dim, 1)
        rows.append(block)
    return len(sp.Matrix.vstack(*rows).nullspace())


def vertex(k1, k2):
    k3 = [x + y for x, y in zip(k1, k2)]
    return [(0, 1, k1), (1, 1, k2), (2, -1, k3)]


assert solutions([vertex((5, 3), (5, -3))], 3) == 1
assert solutions([vertex((1, 0), (2, 0))], 3) == 2  # collinear
assert solutions([vertex((1, 1), (2, 2))], 3) == 2
assert solutions([vertex((1, 1), (2, 2)), vertex((2, 2), (1, 1))], 3) == 1
# elastic A+B -> A+B
assert solutions([[(0, 1, (5, 3)), (1, 1, (5, -3)), (0, -1, (5, -3)), (1, -1, (5, 3))]], 2) == 1
assert solutions([[(0, 1, (5, 3)), (1, 1, (5, -3)), (0, -1, (5, 3)), (1, -1, (5, -3))]], 2) == 2
# disconnected sectors
two = [vertex((5, 3), (5, -3)), [(i + 3, n, k) for i, n, k in vertex((5, 3), (5, -3))]]
assert solutions(two, 6) == 2
# four waves in 1+1 cannot be forced by one configuration
assert solutions([[(0, 1, (5, 3)), (1, 1, (5, -3)), (2, -1, (4, 1)), (3, -1, (6, -1))]], 4) > 1

# threshold countermodel
lam, mu = (1, 4, 3), (1, 2, 3)
assert lam[0] * mu[0] + lam[1] * mu[1] == lam[2] * mu[2]
assert mu[0] + mu[1] == mu[2]
# phase matching dropped
p = [sp.Matrix(v) for v in ((5, 3), (10, -6), (15, -3))]
ks = [p[0], p[1] / 2, p[2]]
assert p[0] + p[1] == p[2] and ks[0] + ks[1] != ks[2]
assert all(v[0] > abs(v[1]) for v in ks)
# momentum conservation dropped
q1, q2 = sp.Matrix([5, 3]), sp.Matrix([5, -3])
assert q1 + 2 * q2 != q1 + q2
# unit counting dropped
assert q1 + 2 * (sp.Rational(1, 2) * q2) == q1 + q2 and q1 + q2 == sp.Matrix([10, 0])

# Manley-Rowe for spatially uniform complex fields (c = 1)
a1, a2, a3, g = sp.symbols("a1 a2 a3 g", real=True, nonzero=True)
m1, m2, m3 = sp.symbols("m1 m2 m3", real=True)
f = sp.symbols("f1 f2 f3")
h = sp.symbols("h1 h2 h3")  # conjugates
acc = [
    -m1**2 * f[0] - g * f[2] * h[1] / a1,
    -m2**2 * f[1] - g * f[2] * h[0] / a2,
    -m3**2 * f[2] - g * f[0] * f[1] / a3,
]
swap = dict(zip(f + h, h + f))
dJ = [
    sp.expand(sp.I * a * (h[i] * acc[i] - f[i] * acc[i].subs(swap, simultaneous=True)))
    for i, a in enumerate((a1, a2, a3))
]
assert dJ[0] != 0
assert sp.expand(dJ[0] - dJ[1]) == 0 and sp.expand(dJ[0] + dJ[2]) == 0
assert sp.expand(dJ[0] - dJ[2]) != 0  # negative control
# without unit counting: transfers (1,2,1) with steps (1,1/2,1) conserve momentum
q1, q2 = sp.Matrix([5, 3]), sp.Matrix([5, -3])
p_ = [q1, q2 / 2, q1 + q2]
assert p_[0] + 2 * p_[1] - p_[2] == sp.zeros(2, 1)
assert p_[0] + p_[1] - p_[2] != sp.zeros(2, 1)  # it is not (B) with m = n
print("PASS R223 F03")
