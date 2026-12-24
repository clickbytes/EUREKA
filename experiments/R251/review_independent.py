"""R251 reviewer checks. Exact arithmetic or symbolic limits. Run from any directory."""
from itertools import product, combinations_with_replacement
from sympy import Rational as R, Symbol, diff, exp, limit, log, oo, simplify

T = Symbol("T", positive=True)
x = Symbol("x", positive=True)


# F01: repair of M2 with C > 0 on both sides (g0 = 1 and 2, gap 1)
def S_two(g0, b):  # g0 ground states, one level at energy 1, b = 1/T
    Z = g0 + exp(-b)
    return log(Z) + b * exp(-b) / Z


assert limit(S_two(1, x), x, oo) == 0 and limit(S_two(2, x), x, oo) == log(2)
for g in (1, 2):
    C = T * diff(S_two(g, 1 / T), T)
    assert simplify(C - g * exp(-1 / T) / (T**2 * (g + exp(-1 / T))**2)) == 0

# F02: classical oscillators keep a single ground point and break HS
S_osc = lambda w: log(T / w) + 1
assert simplify(S_osc(1) - S_osc(2) - log(2)) == 0
assert diff(S_osc(1) - S_osc(2), T) == 0


# F02: pinned ice. A vertex with west and south inward has one exit pair.
def forced():
    return [(e, n) for e, n in product((1, -1), repeat=2) if 1 - e + 1 - n == 0]


assert forced() == [(1, 1)]  # arrows: +1 = east/north; induction over vertices


# torus: all reversals of the checkerboard cycles are ice states (L = 4)
def torus(L):
    h = {(i, j): (-1) ** (i + j) for i in range(L) for j in range(L)}
    v = {(i, j): -(-1) ** (i + j) for i in range(L) for j in range(L)}
    cyc = [(i, j) for i in range(L) for j in range(L) if (i + j) % 2 == 0]
    seen = set()
    for bits in product((1, -1), repeat=len(cyc)):
        hh, vv = dict(h), dict(v)
        for s, (i, j) in zip(bits, cyc):
            for d, key in ((hh, (i, j)), (hh, (i, (j + 1) % L)),
                           (vv, (i, j)), (vv, ((i + 1) % L, j))):
                d[key] *= s
        for i in range(L):
            for j in range(L):  # h[i,j] leaves (i,j) east, v[i,j] leaves north
                assert hh[(i - 1) % L, j] - hh[i, j] + vv[i, (j - 1) % L] - vv[i, j] == 0
        seen.add((tuple(sorted(hh.items())), tuple(sorted(vv.items()))))
    return len(seen)


assert torus(4) == 2 ** 8

# F02: infinite local dimension. Z <= W + e^{-(b-b0)E*} Z(b0), term by term.
q0, q = R(1, 2), R(1, 8)  # e^{-b0}, e^{-b}, integer energies
levels = [(n, n + 1) for n in range(40)]
for cut in (0, 3, 10):
    W = sum(g for e, g in levels if e <= cut)
    assert sum(g * q**e for e, g in levels) <= W + (q / q0)**cut * sum(g * q0**e for e, g in levels)

# F02: without lim ln Z/N take H_N = 0 for even N and a unique gapped ground state
# (energy N) for odd N: at beta = 3, ln Z_N/N -> ln 2 or 0 along the two subsequences.
N = Symbol("N", positive=True)
assert limit(log(1 + (2**N - 1) * exp(-3 * N)) / N, N, oo) == 0
assert simplify(log(2**N) / N - log(2), force=True) == 0

# F03: OVER does not follow from connected X, continuous S(0,X), C > 0
X = Symbol("X")
S = 2 * X + T / (T + 1)  # X in [0,1]
assert limit(S, T, 0) == 2 * X
assert simplify(diff(S, T) - 1 / (T + 1)**2) == 0
assert limit(S.subs(X, 0), T, oo) == 1 < limit(S.subs(X, 1), T, 0) == 2
# yet UN still fails there: (T=1, X=0) -> (0, X=1/4)
assert S.subs({X: 0, T: 1}) == limit(S.subs(X, R(1, 4)), T, 0)

# F03: ideal gas has S(0,V) = -oo for all V, although differences do not vanish
assert limit(log(1) + R(3, 2) * log(T), T, 0) == -oo == limit(log(2) + R(3, 2) * log(T), T, 0)


# F04: qubit, rho = 1/2, bath span with e^{-beta Delta} = r
def w_min(gam, rho=(R(1, 2), R(1, 2)), g0=1):
    Z = sum(gam)
    ev = sorted(p * g / Z for p in rho for g in gam)
    return sum(ev[:(len(rho) - g0) * len(gam)])


for r in (R(1, 100), R(1, 4), R(9, 10)):
    best = r / (1 + r)
    grid = [r, (1 + r) / 2, R(1)]
    for d in (2, 3, 4, 5, 6):
        for mid in combinations_with_replacement(grid, d - 2):
            assert w_min([R(1), r, *mid]) >= best
    assert w_min([R(1), r]) == best
    assert best / (R(1, 2) * r) == 2 / (1 + r)  # factor above the stated floor

# F04: rank > g0 is enough for a floor (qutrit of rank 2, g0 = 1)
r = R(1, 4)
assert w_min([R(1), r], rho=(R(0), R(1, 3), R(2, 3))) >= (2 - 1) * R(1, 3) * r > 0

# F05: frozen units with gaps X*kT_f, X = 1, 2: g0 = 1 for both, entropies differ
def h(gap):
    p = 1 / (1 + exp(gap))
    return -p * log(p) - (1 - p) * log(1 - p)


assert (h(1) - h(2)).evalf(30) > R(1, 10)
# Second round: in finite dimension a floor exists exactly when rank > g0
for d, g0 in ((3, 1), (3, 2), (4, 2)):
    for rank in range(1, d + 1):
        rho = [R(0)] * (d - rank) + [R(k, rank * (rank + 1) // 2) for k in range(1, rank + 1)]
        for gam in ([R(1), R(1, 4)], [R(1), R(1, 2), R(1, 4)]):
            w = w_min(gam, rho=rho, g0=g0)
            if rank <= g0:
                assert w == 0
            else:
                assert w >= (rank - g0) * R(1, rank * (rank + 1) // 2) * R(1, 4) > 0

# Second round: alternating model against H = 0, both with sigma0 = ln 2.
# Odd N, beta = 3: s = ln Z/N + beta <E>/N -> 0, so the difference stays ln 2.
Z = 1 + (2**N - 1) * exp(-3 * N)
U = (2**N - 1) * N * exp(-3 * N) / Z
assert limit(log(Z) / N, N, oo) == 0 and limit(3 * U / N, N, oo) == 0

print("PASS R251 review")
