"""R240/F04 exact checks of the elementary steps of the selection principles."""
from itertools import product
import sympy as sp

B = (0, 1)
# Step 0: isotropization of an arbitrary box.
P = {}
for x, y in product(B, B):
    p, q, r = sp.symbols(f'p{x}{y} q{x}{y} r{x}{y}')
    P.update({(0, 0, x, y): p, (0, 1, x, y): q, (1, 0, x, y): r, (1, 1, x, y): 1 - p - q - r})
win = sum(P[a, b, x, y] for a, b, x, y in P if a ^ b == x & y) / 4
for a, b, x, y in product(B, B, B, B):
    got = sum(P[a ^ (s & x) ^ t, b ^ (r & y) ^ (r & s) ^ t, x ^ r, y ^ s] for r, s, t in product(B, B, B)) / 8
    want = win / 2 if a ^ b == x & y else (1 - win) / 2
    assert sp.expand(got - want) == 0

# IC: nested protocol, exact enumeration for n = 1, 2.
E = sp.Symbol('E')
pe = lambda e: (1 - E) / 2 if e else (1 + E) / 2
for n in (1, 2):
    N = 2 ** n
    for data in product(B, repeat=N):
        for k in range(N):
            total = 0
            for errs in product(B, repeat=N - 1):          # one box per tree node
                it = iter(errs)
                level, idx, outs = list(data), k, []
                correction = 0
                while len(level) > 1:
                    nxt = []
                    for j in range(len(level) // 2):
                        u0, u1 = level[2 * j], level[2 * j + 1]
                        a, e = 0, next(it)                 # Alice output (value irrelevant)
                        msg = u0 ^ a
                        nxt.append(msg)
                        if j == idx // 2:
                            y = idx % 2
                            b = a ^ ((u0 ^ u1) & y) ^ e
                            correction ^= b
                    level, idx = nxt, idx // 2
                guess = level[0] ^ correction
                w = 1
                for e in errs:
                    w *= pe(e)
                if guess == data[k]:
                    total += w
            assert sp.expand(total - (1 + E ** n) / 2) == 0

# entropy inequality: series coefficients are positive, first one is 1/2.
z = sp.Symbol('z')
f = (1 + z) * sp.log(1 + z) / 2 + (1 - z) * sp.log(1 - z) / 2
ser = sp.series(f, z, 0, 12).removeO()
assert all(ser.coeff(z, 2 * j) == sp.Rational(1, 2 * j * (2 * j - 1)) for j in range(1, 6))
assert sp.simplify(sp.diff(f - z ** 2 / 2, z, 2) - z ** 2 / (1 - z ** 2)) == 0    # convex, zero at z=0
# E = 3/4, one box: I = 2(1-h(7/8)) < 1  <=>  h(7/8) > 1/2  <=>  8^7 > 2*7^7
assert 8 ** 7 > 2 * 7 ** 7
assert 2 * sp.Rational(9, 16) > 1          # negative control: nesting does violate at E = 3/4

# ML: one extra coordinate turns connected correlators into unit vectors.
al, be, C = sp.symbols('al be C')
u1, u2, v1, v2 = sp.symbols('u1 u2 v1 v2')
assert sp.expand(sp.Matrix([u1, u2, al]).dot(sp.Matrix([v1, v2, be])) - (u1 * v1 + u2 * v2 + al * be)) == 0
p, m = sp.symbols('p m', real=True)
# (p+m)^2 <= 2(p^2+m^2) = 8 for p = |v0+v1|, m = |v0-v1| with unit vectors.
assert sp.expand(2 * (p ** 2 + m ** 2) - (p + m) ** 2 - (p - m) ** 2) == 0
# PR correlators have no joint distribution: X0=Y0=X1 and X0=Y1=-X1.
assert not any(x0 == y0 and x0 == y1 and x1 == y0 and x1 == -y1 for x0, x1, y0, y1 in product((1, -1), repeat=4))

# Trivial communication complexity threshold.
thr = 8 * ((3 + sp.sqrt(6)) / 6 - sp.Rational(1, 2))
assert sp.simplify(thr - 4 * sp.sqrt(6) / 3) == 0 and thr ** 2 > 8

# Local orthogonality: ten events on two copies of an isotropic box.
ev = """1111|0000 1100|1010 0100|1100 0011|0001 0010|0111 1011|0000 0101|1100 1101|1100 1010|0110 1001|0100"""
ev = [tuple(tuple(map(int, s)) for s in e.split('|')) for e in ev.split()]
assert len(ev) == 10
assert all(any(x[k] == x2[k] and a[k] != a2[k] for k in range(4))
           for i, (a, x) in enumerate(ev) for a2, x2 in ev[i + 1:])
q = sp.Symbol('q', positive=True)
cell = lambda a, x, i, j: (1 + q) / 4 if a[i] ^ a[j] == x[i] & x[j] else (1 - q) / 4
tot = sp.expand(sum(cell(a, x, 0, 1) * cell(a, x, 2, 3) for a, x in ev))
assert tot == sp.Rational(5, 8) + q / 4 + 3 * q ** 2 / 8
root = (sp.sqrt(10) - 1) / 3
assert sp.expand(tot.subs(q, root) - 1) == 0 and root ** 2 > sp.Rational(1, 2)

# P* of Pompili and Weilenmann: elementary numbers only.
F = sp.Rational
rows = {(0, 0): [F(1, 16), F(3, 16), 0, F(3, 4)], (0, 1): [F(1, 4), 0, F(1, 4), F(1, 2)],
        (1, 0): [F(1, 16), F(3, 16), 0, F(3, 4)], (1, 1): [0, F(1, 4), F(1, 2), F(1, 4)]}
T = {(a, b, x, y): rows[x, y][2 * a + b] for x, y in rows for a, b in product(B, B)}
assert all(sum(r) == 1 for r in rows.values())
for a, x in product(B, B):
    assert T[a, 0, x, 0] + T[a, 1, x, 0] == T[a, 0, x, 1] + T[a, 1, x, 1]
for b, y in product(B, B):
    assert T[0, b, 0, y] + T[1, b, 0, y] == T[0, b, 1, y] + T[1, b, 1, y]
Ax = {x: sum((-1) ** a * T[a, b, x, 0] for a, b in product(B, B)) for x in B}
By = {y: sum((-1) ** b * T[a, b, 0, y] for a, b in product(B, B)) for y in B}
Ec = {(x, y): sum((-1) ** (a + b) * T[a, b, x, y] for a, b in product(B, B)) for x, y in rows}
assert Ec[0, 0] + Ec[0, 1] + Ec[1, 0] - Ec[1, 1] == F(9, 4)
D = {(x, y): sp.radsimp((Ec[x, y] - Ax[x] * By[y]) / sp.sqrt((1 - Ax[x] ** 2) * (1 - By[y] ** 2))) for x, y in rows}
lhs = sum((-1) ** (x * y) * sp.asin(D[x, y]) for x, y in rows)
others = [sum((-1) ** int((x, y) == k) * sp.asin(D[x, y]) for x, y in rows) for k in rows]
assert all(abs(float(sp.N(v, 30))) < float(sp.pi) for v in others + [lhs])
assert any(v != 0 for v in Ax.values())
print('PASS R240/F04')
