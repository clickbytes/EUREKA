"""R251 F02: ground degeneracy, gap bound, and square ice with pinned boundary."""
from itertools import product
from math import comb
from mpmath import mp, mpf, exp, log

mp.dps = 60


def entropy(levels, beta):
    w = [g * exp(-beta * e) for e, g in levels]
    Z = sum(w)
    return log(Z) + beta * sum(wi * e for wi, (e, _) in zip(w, levels)) / Z


levels = [(0, 3), (1, 2), (mpf(5) / 2, 7)]
g0, D, Delta = 3, 12, 1
for beta in (1, 2, 5, 20, 80):
    ex = entropy(levels, beta) - log(g0)
    assert 0 <= ex <= mpf(D - g0) / g0 * (1 + beta * Delta) * exp(-beta * Delta)
assert entropy(levels, 80) - log(1) > 1  # negative control: limit is ln 3, not 0


def vertices(L, h, v):
    """h[i][j], i=0..L; v[i][j], j=0..L; +1 means east/north. q = in - 2."""
    return [[(h[i][j] - h[i + 1][j] + v[i][j] - v[i][j + 1]) // 2
             for j in range(L)] for i in range(L)]


def ground_count(L, pinned):
    """Number of zero-energy states, row by row (exact transfer count)."""
    bits = (1, -1)
    rows = {(1,) * L: 1} if pinned else {
        r: 1 for r in product(bits, repeat=L)}
    for _ in range(L):  # one row of vertices at a time; state = vertical arrows
        new = {}
        for below, n in rows.items():
            partial = [(west, ()) for west in ((1,) if pinned else bits)]
            for i in range(L):
                nxt = []
                for west, above in partial:
                    for east, north in product(bits, repeat=2):
                        if pinned and i == L - 1 and east != 1:
                            continue
                        if (west - east + below[i] - north) == 0:
                            nxt.append((east, above + (north,)))
                partial = nxt
            for _, above in partial:
                new[above] = new.get(above, 0) + n
        rows = new
    return rows.get((1,) * L, 0) if pinned else sum(rows.values())


for L in range(1, 8):
    assert ground_count(L, True) == 1
assert ground_count(4, False) > 2 ** 4  # negative control: free boundary is degenerate


def reference(L):
    # code index i is one above the note: h[i] is west of vertex i
    h = [[-((-1) ** (i + j)) for j in range(L)] for i in range(L + 1)]
    v = [[(-1) ** (i + j) for j in range(L + 1)] for i in range(L)]
    for j in range(L):
        h[0][j] = h[L][j] = 1
    for i in range(L):
        v[i][0] = v[i][L] = 1
    return h, v


for L in (7, 8):
    h, v = reference(L)
    q0 = vertices(L, h, v)
    assert all(q0[i][j] == 0 for i in range(1, L - 1) for j in range(1, L - 1))
    assert sum(q * q for r in q0 for q in r) <= 16 * L
    # plaquette with lower-left vertex (i,j), all four corners interior
    cyc = [(i, j) for i in range(1, L - 2) for j in range(1, L - 2) if (i + j) % 2 == 0]
    assert len(cyc) >= (L - 3) ** 2 // 2
    edges = []
    for i, j in cyc:
        # h index i+1 is the edge from vertex i to vertex i+1
        p = [("h", i + 1, j), ("v", i + 1, j + 1), ("h", i + 1, j + 1), ("v", i, j + 1)]
        vals = [(h if t == "h" else v)[a][b] for t, a, b in p]
        assert vals in ([1, 1, -1, -1], [-1, -1, 1, 1]), vals
        edges += p
        hh = [r[:] for r in h]
        vv = [r[:] for r in v]
        for t, a, b in p:
            (hh if t == "h" else vv)[a][b] *= -1
        assert vertices(L, hh, vv) == q0
    assert len(edges) == len(set(edges))  # disjoint, so all subsets are distinct

# convexity step: ln Z(lam b) >= ln Z(b) + (1-lam) b <E>
for beta in (mpf(1) / 3, 2, 9):
    w = [g * exp(-beta * e) for e, g in levels]
    U = sum(wi * e for wi, (e, _) in zip(w, levels)) / sum(w)
    lam = mpf(1) / 2
    w2 = sum(g * exp(-lam * beta * e) for e, g in levels)
    assert log(w2) >= log(sum(w)) + (1 - lam) * beta * U
# tail bound with beta0, no finite local dimension used
for cut in (0, 1, 3):
    Zb = lambda b: sum(g * exp(-b * e) for e, g in levels)
    Wc = sum(g for e, g in levels if e <= cut)
    assert Zb(5) <= Wc + exp(-(5 - 1) * cut) * Zb(1)

# alternating H_N: sigma_0 = ln 2 but s_N -> 0 on odd N without a limit of ln Z/N
n, beta = 401, mpf(3)
w = (mpf(2) ** n - 1) * exp(-beta * n)
s_odd = (log(1 + w) + beta * n * w / (1 + w)) / n
assert s_odd < mpf("1e-100") and abs(log(mpf(2) ** 400) / 400 - log(2)) < mpf("1e-50")
print("ok F02")
