"""R228/F02: contracted Bianchi identity, Lambda term, Gauss-Bonnet in D = 4 and D = 5."""
import itertools
import random

import sympy as sp

from curv import riemann

# 1. Bianchi identity on the most general third jet at a point with g = eta, dg = 0.
# Only third derivatives enter d(Ricci) there; all 200 are free symbols.
eta = [-1, 1, 1, 1]
g3 = {(p, q): sp.Symbol("g%d%d_%d%d%d" % (p + q))
      for p in itertools.combinations_with_replacement(range(4), 2)
      for q in itertools.combinations_with_replacement(range(4), 3)}
assert len(g3) == 200
G3 = lambda a, b, c, d, e: g3[tuple(sorted((a, b))), tuple(sorted((c, d, e)))]
ddGam = lambda r, m, n, l, s: (G3(r, n, m, l, s) + G3(r, m, n, l, s) - G3(m, n, r, l, s)) / 2
dRic = {(s, m, n): sum(eta[l] * (ddGam(l, m, n, l, s) - ddGam(l, m, l, n, s)) for l in range(4))
        for s in range(4) for m in range(4) for n in range(4)}
dR = [sum(eta[m] * dRic[s, m, m] for m in range(4)) for s in range(4)]


def div(k):
    return [sp.expand(sum(eta[m] * (dRic[m, m, n] - k * (eta[n] if m == n else 0) * dR[m]) for m in range(4)))
            for n in range(4)]


assert div(sp.Rational(1, 2)) == [0, 0, 0, 0]
assert any(x != 0 for x in div(0))                     # control: Ricci alone is not conserved
assert any(x != 0 for x in div(sp.Rational(1, 4)))     # control: trace-free Ricci is not either


# 2. Gauss-Bonnet tensor as a function of an algebraic curvature tensor at a point.
def gauss_bonnet(R, D):
    sig = [-1] + [1] * (D - 1)
    I = range(D)
    ric = {(b, d): sp.expand(sum(sig[a] * R(a, b, a, d) for a in I)) for b in I for d in I}
    S = sp.expand(sum(sig[a] * ric[a, a] for a in I))
    ric2 = sum(sig[a] * sig[b] * ric[a, b] ** 2 for a in I for b in I)
    riem2 = sum(sig[a] * sig[b] * sig[c] * sig[d] * R(a, b, c, d) ** 2
                for a in I for b in I for c in I for d in I)
    inv = sp.expand(S**2 - 4 * ric2 + riem2)
    H = {}
    for m in I:
        for n in range(m, D):
            val = (S * ric[m, n] - 2 * sum(sig[a] * ric[m, a] * ric[a, n] for a in I)
                   - 2 * sum(sig[a] * sig[b] * R(m, a, n, b) * ric[a, b] for a in I for b in I)
                   + sum(sig[a] * sig[b] * sig[c] * R(m, a, b, c) * R(n, a, b, c) for a in I for b in I for c in I))
            H[m, n] = sp.expand(2 * val - (sig[m] if m == n else 0) * inv / 2)
    return H


# D = 4: 20 free components (21 pair-symmetric minus one Bianchi relation)
pairs = list(itertools.combinations(range(4), 2))
sym = {(i, j): sp.Symbol(f"R{i}{j}") for i in range(6) for j in range(i, 6)}
ix = {p: i for i, p in enumerate(pairs)}
# first Bianchi: R0123 + R0231 + R0312 = 0, with R0231 = -R(02,13)
sym[ix[0, 3], ix[1, 2]] = -sym[ix[0, 1], ix[2, 3]] + sym[ix[0, 2], ix[1, 3]]


def R4(a, b, c, d):
    if a == b or c == d:
        return 0
    s = (1 if a < b else -1) * (1 if c < d else -1)
    i, j = sorted((ix[tuple(sorted((a, b)))], ix[tuple(sorted((c, d)))]))
    return s * sym[i, j]


for a, b, c, d in itertools.product(range(4), repeat=4):
    assert sp.expand(R4(a, b, c, d) + R4(a, c, d, b) + R4(a, d, b, c)) == 0
assert len(set().union(*[sp.sympify(v).free_symbols for v in sym.values()])) == 20
assert all(v == 0 for v in gauss_bonnet(R4, 4).values())

# D = 5: an algebraic curvature tensor built from symmetric matrices gives H != 0
random.seed(228)
h = sp.zeros(5)
for i in range(5):
    for j in range(i, 5):
        h[i, j] = h[j, i] = random.randint(-3, 3)
R5 = lambda a, b, c, d: h[a, c] * h[b, d] - h[a, d] * h[b, c]
assert any(v != 0 for v in gauss_bonnet(R5, 5).values())

# 3. Explicit metric: S^2(a) x S^2(b), times a line for D = 5
t, th1, ph1, th2, ph2 = sp.symbols("t th1 ph1 th2 ph2")
a, b = sp.symbols("a b", positive=True)


def product_H(D):
    # Euclidean product metric; the line, when present, is the last coordinate
    x = [th1, ph1, th2, ph2] + ([t] if D == 5 else [])
    g = sp.diag(*([a**2, a**2 * sp.sin(th1) ** 2, b**2, b**2 * sp.sin(th2) ** 2] + ([1] if D == 5 else [])))
    R, ric, S, gi = riemann(g, x)
    low = lambda p, q, r, s: g[p, p] * R[p, q, r, s]
    I = range(D)
    ric2 = sum(gi[p, p] * gi[q, q] * ric[p, q] ** 2 for p in I for q in I)
    riem2 = sum(gi[p, p] * gi[q, q] * gi[r, r] * gi[s, s] * low(p, q, r, s) ** 2
                for p in I for q in I for r in I for s in I)
    inv = sp.simplify(S**2 - 4 * ric2 + riem2)
    H = []
    for m in I:
        val = (S * ric[m, m] - 2 * sum(gi[p, p] * ric[m, p] ** 2 for p in I)
               - 2 * sum(gi[p, p] * gi[q, q] * low(m, p, m, q) * ric[p, q] for p in I for q in I)
               + sum(gi[p, p] * gi[q, q] * gi[r, r] * low(m, p, q, r) ** 2 for p in I for q in I for r in I))
        H.append(sp.simplify(2 * val - g[m, m] * inv / 2))
    return H, inv


H4, inv4 = product_H(4)
H5, inv5 = product_H(5)
assert H4 == [0, 0, 0, 0]
assert sp.simplify(inv4 - 8 / (a**2 * b**2)) == 0      # the Lagrangian is not zero; its variation is
assert sp.simplify(H5[4] + 4 / (a**2 * b**2)) == 0 and H5[:4] == [0, 0, 0, 0]
print("PASS F02")
