"""Reviewer checks for R250. Own code; nothing is imported from the author's files.

Rational models; logarithms are evaluated at 80 digits (no sampling, no dynamics).
"""
from fractions import Fraction as F
from itertools import permutations, product

from mpmath import mp, mpf, log, tanh, findroot

mp.dps = 80
TOL = mpf(10) ** -60


def num(q):
    return mpf(q.numerator) / q.denominator


def S(ps):
    return -sum(num(p) * log(num(p)) for p in ps if p)


def marg(P, i):
    out = {}
    for k, v in P.items():
        out[k[i]] = out.get(k[i], 0) + v
    return out


# 1. Balance and strictness: bit memory, three-level canonical bath, all 720 permutations.
g = [F(4, 7), F(2, 7), F(1, 7)]
s = [F(3, 4), F(1, 4)]
states = list(product(range(2), range(3)))
strict = 0
for image in permutations(states):
    P0 = {a: s[a[0]] * g[a[1]] for a in states}
    P1 = {b: P0[a] for a, b in zip(states, image)}
    pm, pb = marg(P1, 0), marg(P1, 1)
    bQ = -sum(num(pb[b] - g[b]) * log(num(g[b])) for b in range(3))
    dS = S(pm.values()) - S(s)
    I = S(pm.values()) + S(pb.values()) - S(P1.values())
    D = sum(num(pb[b]) * log(num(pb[b] / g[b])) for b in range(3))
    assert abs(bQ - (-dS + I + D)) < TOL
    if abs(dS) > TOL:
        assert I + D > TOL
        strict += 1
assert strict > 0

# 2. UNB as written ("given whatever the eraser can use") fails in the IND countermodel.
P = {(0, 0): F(1, 2), (1, 1): F(1, 2)}
cond = S(P.values()) - S(marg(P, 1).values())
assert abs(cond) < TOL and abs(S(marg(P, 0).values()) - log(2)) < TOL

# 3. <exp(-beta Q) 1_success> = 1/2 needs a memory without further states.
#    Hidden-bit map (m,h) -> (h,m), h = 0, no bath: Q = 0 and success is certain.
runs = [(F(1, 2), (h, m)) for m, h in [(0, 0), (1, 0)]]
assert sum(p for p, (m1, _) in runs if m1 == 0) == 1          # not 1/2

# 4. Entanglement is not enough for negative heat: Werner state p = 1/2 is entangled
#    (p > 1/3) and has S(M|B) > 0.
p = F(1, 2)
eig = [(1 + 3 * p) / 4] + [(1 - p) / 4] * 3
assert p > F(1, 3) and S(eig) - log(2) > mpf("0.3")

# 5. Bath of N independent bits, any gaps, any joint unitary: excess >= Delta^2/(2 v N).
#    v = sup x^2 q (1-q), q = 1/(1+e^x); the stationary point solves x tanh(x/2) = 2
#    and x tanh(x/2) is increasing, so it is the only maximum for x > 0.
x0 = findroot(lambda x: x * tanh(x / 2) - 2, mpf("2.4"))
v = x0 ** 2 / (4 * mp.cosh(x0 / 2) ** 2)
assert mpf("0.439") < v < mpf("0.4393")


def h(q):
    return S([q, 1 - q])


def kl(a, b):
    return num(a) * log(num(a / b)) + num(1 - a) * log(num((1 - a) / (1 - b)))


for ps in ([F(1, 2), F(1, 3), F(1, 9), F(1, 50)], [F(1, 2), F(1, 100)],
           [F(1, 2)] + [F(20 - k, 40 + k * k) for k in range(1, 20)]):
    N = len(ps) - 1
    excess = sum(kl(a, b) for a, b in zip(ps, ps[1:]))
    delta = log(2) - h(ps[-1])
    assert excess >= delta ** 2 / (2 * v * N)

# 6. Bath of dimension 2^N with designed energies: excess O(1/N^2).
#    Bands k = 0..M (M = N-1) of 2^k levels and one spare level.
#    Weights w_k ~ ((k+1)(M+1-k))^2.  Map: (m, band k, j) -> (0, band k+1, 2j+m), k < M;
#    top band -> memory 1; spare level -> the two free memory-0 states.


def ladder(N):
    M, d = N - 1, 2 ** N
    a = [((k + 1) * (M + 1 - k)) ** 2 for k in range(M + 1)]
    w = [F(x, sum(a)) for x in a]
    eta = w[M] / d
    top = (1 - eta) * w[M] / d                       # per bath level, from the top band
    # classes: (number of bath levels, canonical weight, final weight in memory 0)
    cls = [(1, (1 - eta) * w[0], eta / 2)]
    cls += [(2 ** k, (1 - eta) * w[k] / 2 ** k, (1 - eta) * w[k - 1] / 2 ** k)
            for k in range(1, M + 1)]
    cls += [(1, eta, eta / 2)]
    assert sum(n for n, _, _ in cls) == d
    assert sum(n * q for n, q, _ in cls) == 1
    assert sum(n * (r0 + top) for n, _, r0 in cls) == 1
    # joint entropy is unchanged (same list of weights before and after)
    before = -sum(2 * n * num(q / 2) * log(num(q / 2)) for n, q, _ in cls)
    after = -sum(n * num(r0) * log(num(r0)) for n, _, r0 in cls) - d * num(top) * log(num(top))
    assert abs(before - after) < TOL
    eps = d * top
    bQ = -sum(n * num(r0 + top - q) * log(num(q)) for n, q, r0 in cls)
    delta = log(2) - h(eps)
    chi = sum((w[k - 1] - w[k]) ** 2 / w[k] for k in range(1, M + 1))
    assert chi * M ** 2 <= 300                       # rigorous bound on the band shift
    return bQ - delta, eps, delta


for N in (8, 16, 32, 64, 128, 256):
    excess, eps, delta = ladder(N)
    M = N - 1
    rw = 2 * delta ** 2 / (log(2 ** N - 1) ** 2 + 4)  # Reeb-Wolf lower bound
    assert rw <= excess <= 40 / mpf(M) ** 2
    assert num(eps) <= mpf(40) / M ** 3
# beats every family of N independent bits at large N
assert ladder(256)[0] < log(2) ** 2 / (2 * v * 256)

# Second round (2026-12-24).
# 7. The written upper bound: K <= 3M(M^2-1)/A <= 90/M^2 and excess - K = O(ln M / M^3).
for N in (3, 4, 8, 16, 32, 64, 128, 256):
    M = N - 1
    f = [(k + 1) * (M + 1 - k) for k in range(M + 1)]
    A = F((M + 2) * ((M + 2) ** 4 - 1), 30)
    assert sum(x * x for x in f) == A
    assert sum((F(f[k - 1] ** 2 - f[k] ** 2, 1)) ** 2 / (A * f[k] ** 2)
               for k in range(1, M + 1)) <= F(3 * M * (M * M - 1)) / A <= F(90, M * M)
    K = sum(num(f[k - 1] ** 2 / A) * log(mpf(f[k - 1] ** 2) / f[k] ** 2) for k in range(1, M + 1))
    assert abs(ladder(N)[0] - K) <= 120 * log(M + 1) / mpf(M) ** 3  # ratio tends to about 90

# 8. Independent bits: all 8! permutations of memory x two unequal bath bits.
q1, q2 = F(1, 3), F(1, 7)
gb = [a * b for a in (1 - q1, q1) for b in (1 - q2, q2)]
states = list(product(range(2), range(4)))
P0 = [F(1, 2) * gb[b] for _, b in states]
lg = {p: log(num(p)) for p in set(P0) | set(gb)}
cache, used = {}, 0
for image in permutations(range(8)):
    end = [None] * 8
    for i, j in enumerate(image):
        end[j] = P0[i]
    mem = (tuple(sorted(end[:4])), tuple(sorted(end[4:])))
    pb = tuple(end[b] + end[4 + b] for b in range(4))
    if (mem, pb) not in cache:
        delta = log(2) - S([sum(mem[0]), sum(mem[1])])
        excess = -sum(num(pb[b] - gb[b]) * lg[gb[b]] for b in range(4)) - delta
        assert delta <= TOL or excess >= delta ** 2 / (4 * v)
        cache[mem, pb] = delta > TOL
    used += cache[mem, pb]
assert used > 0

# 9. The cell formula needs internal equilibrium at the start. Cell 1 has 4 states but is
#    prepared in a known one: the entropy to remove is ln 2, not H(p) + p ln 4 = 2 ln 2.
start = {(0, 0): F(1, 2), (1, 0): F(1, 2)}                     # (cell, microstate)
assert abs(S(start.values()) - log(2)) < TOL < log(2) + log(4) / 2 - S(start.values())

print("PASS R250 review")
