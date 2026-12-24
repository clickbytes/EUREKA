"""F04: N-step reset with bath bits, its excess, and what a finite bath can reach."""
from itertools import permutations, product
from sympy import asin, sqrt, N, pi, log, exp
from common import *

half = R(1, 2)
for ws in ([2, 4], [2, 3, 4], [2, 3, 5, 7, 9, 16]):      # beta E_k = ln w_k
    ps = [half] + [R(1, 1 + w) for w in ws]
    xs = [0] + [ln(w) for w in ws]
    n = len(ws)
    bQ = expand(sum(xs[k] * (ps[k - 1] - ps[k]) for k in range(1, n + 1)))
    excess = expand(sum(D(bern(ps[k - 1]), bern(ps[k])) for k in range(1, n + 1)))
    assert zero(bQ - (ln(2) - H(bern(ps[-1])) + excess))
    assert not zero(bQ - (ln(2) - H(bern(ps[-1]))))       # negative control
    ex = val(excess)
    upper = val(sum((ps[k - 1] - ps[k]) * (xs[k] - xs[k - 1]) for k in range(1, n + 1)))
    assert ex <= upper
    assert ex >= N(2 * (half - ps[-1]) ** 2 / n, 50)
    dtheta = pi / 2 - 2 * asin(sqrt(ps[-1]))
    assert ex >= N(dtheta ** 2 / (4 * n), 50)
# equal steps in x with L = ln N, N = 2^m: excess <= ln N/(2N)
for n in (4, 16, 64):
    L = log(n)
    ps = [1 / (1 + pow(n, R(k, n))) for k in range(n + 1)]
    ex = sum(a * log(a / b) + (1 - a) * log((1 - a) / (1 - b)) for a, b in zip(ps, ps[1:]))
    assert N(ex, 40) <= N(L / (2 * n), 40) and N(ps[-1], 40) <= N(R(1, n), 40)

# finite bath: best success over all permutations equals the Ky Fan sum
for g in ([R(3, 4), R(1, 4)], [R(1, 2), R(1, 3), R(1, 6)], [R(8, 15), R(4, 15), R(2, 15), R(1, 15)]):
    d = len(g)
    P0 = [half * g[b] for m in (0, 1) for b in range(d)]
    kyfan = sum(sorted(P0, reverse=True)[:d])
    best = max(sum(P0[i] for i in c) for c in __import__("itertools").combinations(range(2 * d), d))
    assert best == kyfan < 1
    if d % 2 == 0:
        assert kyfan == sum(sorted(g, reverse=True)[:d // 2])
# equal spectra of products force equal spectra: power sums factor
a, b, g = [R(3, 5), R(2, 5)], [R(7, 10), R(3, 10)], [R(1, 2), R(1, 3), R(1, 6)]
for k in (2, 3):
    assert sum((u * v) ** k for u in a for v in g) == sum(u ** k for u in a) * sum(v ** k for v in g)
    assert sum(u ** k for u in a) != sum(u ** k for u in b)
# N independent two-level systems: excess >= Delta^2/(2 v N), v < 0.4393
v_top = R(4393, 10000)
for k in range(1, 400):
    x = R(k, 40)
    assert N(x ** 2 * exp(x) / (1 + exp(x)) ** 2, 30) < v_top
for ws in ([2, 4], [100], [2, 3, 5, 7, 9, 16]):
    ps = [half] + [R(1, 1 + w) for w in ws]
    ex = val(expand(sum(D(bern(a), bern(b)) for a, b in zip(ps, ps[1:]))))
    delta = val(ln(2) - H(bern(ps[-1])))
    assert ex >= delta ** 2 / (2 * N(v_top, 30) * len(ws))

# 2^N levels, free Hamiltonian: the band permutation
def band(n):
    M, d = n - 1, 2 ** n
    A = sum((k + 1) ** 2 * (M + 1 - k) ** 2 for k in range(M + 1))
    assert 30 * A == (M + 2) * ((M + 2) ** 4 - 1)
    w = [R((k + 1) ** 2 * (M + 1 - k) ** 2, A) for k in range(M + 1)]
    eta = w[M] / d
    lev = [(k, j) for k in range(M + 1) for j in range(2 ** k)] + ["s"]
    g = {l: eta if l == "s" else (1 - eta) * w[l[0]] / 2 ** l[0] for l in lev}
    image = {(m, (k, j)): (0, (k + 1, 2 * j + m)) for m in (0, 1) for k in range(M) for j in range(2 ** k)}
    image.update({(m, (M, j)): (1, lev[m * 2 ** M + j]) for m in (0, 1) for j in range(2 ** M)})
    image.update({(0, "s"): (0, (0, 0)), (1, "s"): (0, "s")})
    assert len(set(image.values())) == len(image) == 2 * d == 2 * len(lev)
    end = dict.fromkeys(lev, 0)
    eps = 0
    for (m, l), (m2, l2) in image.items():
        end[l2] += g[l] / 2
        eps += g[l] / 2 if m2 else 0
    assert sum(g.values()) == 1 and sum(end.values()) == 1 and eps == (1 - eta) * w[M]
    bQ = -sum(N(end[l] - g[l], 60) * N(log(g[l]), 60) for l in lev)
    delta = N(log(2) + eps * log(eps) + (1 - eps) * log(1 - eps), 60)
    K = sum(N(w[k - 1], 60) * N(log(w[k - 1] / w[k]), 60) for k in range(1, M + 1))
    chi = sum((w[k - 1] - w[k]) ** 2 / w[k] for k in range(1, M + 1))
    assert w[0] == w[M] and chi <= R(90, M ** 2) and K <= N(chi, 60)
    return M, bQ - delta, K

for n in (6, 9, 11):
    M, ex, K = band(n)
    assert 0 < ex <= N(R(90, M ** 2), 30)
    assert abs(ex - K) <= N(8 * log(M) / M ** 3 * 30, 30)
print("F04 ok")
