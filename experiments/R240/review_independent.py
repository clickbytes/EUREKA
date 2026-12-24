"""Reviewer's exact checks for R240. Written without importing the author's code."""
from itertools import product
import sympy as sp

PM, B = (1, -1), (0, 1)
XY = list(product(B, B))
h = sp.Rational(1, 2)
r2 = sp.sqrt(2)
I, Z, X = sp.eye(2), sp.diag(1, -1), sp.Matrix([[0, 1], [1, 0]])
kron = sp.kronecker_product
proj = lambda M, a: (I + a * M) / 2
AL, BO = [Z, X], [(Z + X) / r2, (Z - X) / r2]
sgn = lambda x, y: (-1) ** (x * y)
chsh = lambda E: sp.simplify(sp.radsimp(sum(sgn(x, y) * E[x, y] for x, y in XY)))
corr = lambda T: {(x, y): sum(a * b * T[a, b, x, y] for a, b in product(PM, PM)) for x, y in XY}

# 1. Local bound: the sixteen vertices.
assert {a0 * (b0 + b1) + a1 * (b0 - b1) for a0, a1, b0, b1 in product(PM, repeat=4)} == {2, -2}

# 2. Sum of squares with noncommutative symbols.
A0, A1, C0, C1 = sp.symbols('A0 A1 B0 B1', commutative=False)
S = sum((A * (C0 + s * C1) + (C0 + s * C1) * A) / 2 for A, s in ((A0, 1), (A1, -1)))
lhs = sum((A - (C0 + s * C1) / r2) ** 2 for A, s in ((A0, 1), (A1, -1))) / r2
rhs = (A0 ** 2 + A1 ** 2 + C0 ** 2 + C1 ** 2) / r2 - S
assert sp.expand(lhs - rhs) == 0

# 3. JPR on ONE state does not imply commutation: the tracial state.
E, F = proj(Z, 1), proj(X, 1)
assert E * F != F * E
for a, b in product(PM, PM):
    p = (proj(Z, a) * proj(X, b)).trace() / 2
    assert p == sp.Rational(1, 4)          # real, nonnegative, normalized

# 4. Sequential measurements with a general (not Lueders) instrument reach 4.
def ket(i, n=4):
    v = sp.zeros(n, 1); v[i] = 1; return v
idx = lambda u, v: 2 * (u == -1) + (v == -1)
Bobs = [kron(Z, I), kron(I, Z)]
rho = ket(0, 2) * ket(0, 2).T
E4 = {}
for x, y in XY:
    total = 0
    for a in PM:
        # Alice: unbiased outcome a, then prepare |a, a(-1)^x>.
        for i in B:
            K = ket(idx(a, a * (-1) ** x)) * ket(i, 2).T / r2
            total += a * (K * rho * K.T * Bobs[y]).trace()
    E4[x, y] = sp.simplify(total)
assert chsh(E4) == 4

# 5. Born table at the witness, and the author's exceptional-table model with TWO extra parts.
phi = sp.Matrix([1, 0, 0, 1]) / r2
born = {(a, b, x, y): sp.radsimp((phi.T * kron(proj(AL[x], a), proj(BO[y], b)) * phi)[0])
        for a, b, x, y in product(PM, PM, B, B)}
assert chsh(corr(born)) == 2 * r2
pr = {(a, b, x, y): sp.Rational(1 + a * b * sgn(x, y), 4) for a, b, x, y in born}
chi = sp.Matrix([sp.Rational(1, 3), sp.Rational(2, 3), 0, sp.Rational(2, 3)])   # entangled C,D
assert (chi.T * chi)[0] == 1
qcd = {(c, d): (chi.T * kron(proj(Z, c), proj(X, d)) * chi)[0] for c, d in product(PM, PM)}
four = {(a, b, c, d, x, y): pr[a, b, x, y] * qcd[c, d] for a, b, x, y in pr for c, d in qcd}
born4 = {(a, b, c, d, x, y): born[a, b, x, y] * qcd[c, d] for a, b, x, y in born for c, d in qcd}
# every group that does not contain both A and B has the Born marginal
for keep in product(B, repeat=4):
    if keep[0] and keep[1]:
        continue
    for x, y in XY:
        m1, m2 = {}, {}
        for k in (k for k in four if k[4:] == (x, y)):
            g = tuple(k[i] for i in range(4) if keep[i])
            m1[g] = m1.get(g, 0) + four[k]
            m2[g] = m2.get(g, 0) + born4[k]
        assert all(sp.simplify(m1[g] - m2[g]) == 0 for g in m1)

# 6. A CONTINUOUS table that violates CND: p_ab + a b h(cov) min p, two qubit parts.
clip = lambda t: sp.Max(-1, sp.Min(1, t))
def bent(p):
    ea = sum(a * p[a, b] for a, b in p)
    eb = sum(b * p[a, b] for a, b in p)
    cov = sp.radsimp(sum(a * b * p[a, b] for a, b in p) - ea * eb)
    k = clip(sp.radsimp(r2 * cov)) * sp.Min(*p.values())
    return {(a, b): sp.radsimp(p[a, b] + a * b * k) for a, b in p}

T = {}
for x, y in XY:
    t = bent({(a, b): born[a, b, x, y] for a, b in product(PM, PM)})
    T.update({(a, b, x, y): t[a, b] for a, b in t})
assert chsh(corr(T)) == 4 and all(sp.simplify(T[k] - pr[k]) == 0 for k in T)
# marginals, positivity, zero cells and relabelling, on several other tables
q = sp.Rational
tables = [[q(1, 2), q(1, 8), q(1, 8), q(1, 4)], [q(1, 2), 0, q(1, 4), q(1, 4)],
          [q(1, 2), 0, 0, q(1, 2)], [q(1, 10), q(2, 5), q(3, 10), q(1, 5)],
          [q(1, 4)] * 4]
for vals in tables:
    p = dict(zip(product(PM, PM), vals))
    t = bent(p)
    assert all(v >= 0 for v in t.values())
    assert all(t[k] == 0 for k in p if p[k] == 0)
    for a in PM:
        assert sp.simplify(sum(t[a, b] - p[a, b] for b in PM)) == 0
        assert sp.simplify(sum(t[b, a] - p[b, a] for b in PM)) == 0
    flip = bent({(-a, b): p[a, b] for a, b in p})
    assert all(sp.simplify(flip[-a, b] - t[a, b]) == 0 for a, b in p)
assert bent(dict(zip(product(PM, PM), tables[0]))) != dict(zip(product(PM, PM), tables[0]))
assert bent(dict(zip(product(PM, PM), tables[4]))) == dict(zip(product(PM, PM), tables[4]))  # control

# 7. Uniqueness of the value 4 under no signalling: E forced, marginals forced.
m = sp.symbols('m0:4')   # <A0> <A1> <B0> <B1>
eqs = [m[x] - sgn(x, y) * m[2 + y] for x, y in XY]      # ab = sgn surely
assert sp.solve(eqs, m, dict=True) == [dict.fromkeys(m, 0)]

# 8. Selection numbers.
ev = "1111 0000,1100 1010,0100 1100,0011 0001,0010 0111,1011 0000,0101 1100,1101 1100,1010 0110,1001 0100"
ev = [[tuple(map(int, s)) for s in e.split()] for e in ev.split(',')]
assert all(any(x[k] == y[k] and a[k] != c[k] for k in range(4))
           for i, (a, x) in enumerate(ev) for c, y in ev[i + 1:])
s = sp.Symbol('s')
w = lambda a, b, x, y: (1 + s) / 4 if a ^ b == x & y else (1 - s) / 4
tot = sp.expand(sum(w(a[0], a[1], x[0], x[1]) * w(a[2], a[3], x[2], x[3]) for a, x in ev))
assert tot.subs(s, 1) == sp.Rational(5, 4)
root = max(sp.solve(tot - 1, s))
assert abs(float(4 * root) - 2.883) < 1e-3
assert abs(float(8 * ((3 + sp.sqrt(6)) / 6) - 4) - 3.266) < 1e-3
# Second round.
# 9. The continuous model fails no signalling towards a GROUP, also for the pure pair Phi.
# A third uncorrelated part |0> measured in Z turns the pair back to Born, by the model's definition.
pair_alone = bent({(a, b): born[a, b, 0, 0] for a, b in product(PM, PM)})
with_third = {(a, b): born[a, b, 0, 0] for a, b in product(PM, PM)}   # three measured parts: Born
assert any(sp.simplify(pair_alone[k] - with_third[k]) != 0 for k in with_third)

# 10. Continuity at a product state, on the family p = (1 + a b t)/4, 0 <= t <= 1/sqrt2.
t = sp.Symbol('t', positive=True)
shift = r2 * t * (1 - t) / 4                  # h(C) min p with C = t
assert shift.subs(t, 0) == 0
for val in (q(1, 100), q(1, 2)):
    got = bent({(a, b): (1 + a * b * val) / 4 for a, b in product(PM, PM)})
    assert all(sp.simplify(got[a, b] - (1 + a * b * val) / 4 - a * b * shift.subs(t, val)) == 0 for a, b in got)

# 11. Certainty on every proper set of cells that carries all the weight.
for vals in tables:
    p = dict(zip(product(PM, PM), vals))
    got = bent(p)
    assert sp.simplify(sum(got[k] for k in p if p[k] != 0) - 1) == 0
print('PASS R240 review')
