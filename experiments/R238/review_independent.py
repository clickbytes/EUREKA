"""R238 independent review checks. Derived from PLAN.md. Exact arithmetic."""
from itertools import combinations_with_replacement
from sympy import (Matrix, Rational as R, binomial, diff, exp, expand, log,
                   simplify, sqrt, symbols, together)


def free(levels, n):
    """number of free constants of ln f for n copies with weight in the total only"""
    seen, rows = {}, []
    for c in combinations_with_replacement(range(len(levels)), n):
        occ = [c.count(i) for i in range(len(levels))]
        tot = expand(sum(levels[i] for i in c))
        if tot in seen:
            rows.append([a - b for a, b in zip(occ, seen[tot])])
        else:
            seen[tot] = occ
    return len(levels) - (Matrix(rows).rank() if rows else 0)


# composition, discrete
assert all(free([0, 1, sqrt(2)], n) == 3 for n in range(1, 7))
assert free([0, 1, 3], 2) == 3 and free([0, 1, 3], 3) == 2
for N in (3, 4, 5):  # no n works for every lattice spectrum
    assert free([0, 1, N], N - 1) == 3 and free([0, 1, N], N) == 2
# incommensurate, yet not every weight passes
assert free([0, 1, 2, sqrt(2)], 2) == 3 < 4
assert free([0, 1, sqrt(2), 1 + sqrt(2)], 2) == 3 < 4
# infinitely many rational levels 1-1/k: no common lattice, finite subsets forced
assert free([0, R(1, 2), R(2, 3)], 4) == 2

# two bands [0,1], [10,11], two copies: the three sum bands are disjoint
bands = [(0, 2), (10, 12), (20, 22)]
assert all(bands[i][1] < bands[i + 1][0] for i in range(2))
# hence f = c1 exp(-x) and c2 exp(-x) with any c2/c1 passes

# bath: straightness is needed only at the sampled energies
E, b, d = symbols("E b d", positive=True)
from sympy import cos, pi, symbols as sy
k = sy("k", integer=True)
lnOm = lambda x: b * x + cos(2 * pi * x / d)
assert simplify(lnOm(E - k * d) - lnOm(E) + b * k * d) == 0
assert simplify(diff(lnOm(E), E, 2)) != 0

# bath with an exchanged charge: equal energy, unequal bath count (PRD fails)
N, Q, En = 6, 4, 2
W = lambda e, q: binomial(N, Q - q) * binomial(Q - q, En - e)
assert W(0, 0) != W(0, 1)

# dynamics: balance on probes with small gaps does not fix r at large gaps
def lnr(x):
    return -x if abs(x) < 1 else -2 * x


for x in (R(1, 4), -R(1, 3), R(2, 5)):
    for y in (R(1, 5), -R(1, 4), R(1, 3)):
        assert lnr(x) + lnr(y) == lnr(x + y)  # probes |x|,|y|<1/2 balance
assert lnr(-5) == -lnr(5)
assert lnr(5) != -5  # two-level system with gap 5 is not at exp(-5)
# three distinct gaps: any counts give a ratio that depends on the gap only
lv = [0, 1, sqrt(2)]
gaps = {expand(lv[j] - lv[i]) for i in range(3) for j in range(3) if i != j}
assert len(gaps) == 6

# driven ring
x, F = symbols("x F", positive=True)
K = Matrix([[0, x, x**2], [1, 0, x], [F, 1, 0]])
Gen = K - Matrix.diag(*[sum(K.row(i)) for i in range(3)])
vec = Matrix([F * (1 + x) + 1, x * (1 + x + F), x**2 * (2 + x)])
assert (Gen.T * vec).expand() == Matrix([0, 0, 0])
v = vec.subs({x: R(1, 2), F: 4})
assert list(v / sum(v)) == [R(56, 83), R(22, 83), R(5, 83)]
assert len(set(vec.subs({x: R(3, 4), F: R(5, 16)}))) == 1

# entropy without continuity: H = S - c sum d(p)^2/p, d a real derivation
p, dp = symbols("p dp", real=True)
q1, q2, e1 = symbols("q1 q2 e1", real=True)
q = [q1, q2, 1 - q1 - q2]
dq = [e1, p * 0, -e1]
dq[1] = symbols("e2", real=True)
dq[2] = -dq[0] - dq[1]
lhs = sum((qj * dp + p * dj) ** 2 / (p * qj) for qj, dj in zip(q, dq))
rhs = dp**2 / p + p * sum(dj**2 / qj for qj, dj in zip(q, dq))
assert simplify(together(lhs - rhs)) == 0  # strong additivity is exact
t, U, a, c, s = symbols("t U a c s", real=True)
P = [1 - U / 2 - t / 2, t, U / 2 - t / 2]
var = 2 * U - t - U**2
assert expand(P[1] + 4 * P[2] - U**2 - var) == 0
# minimum of sum d_i^2/p_i with sum d=0, sum i d=a is a^2/var
dv = [-(a + s) / 2, s, (a - s) / 2]
quad = sum(dv[i] ** 2 / P[i] for i in range(3))
smin = a * t * (1 - U) / var
assert simplify(together(diff(quad, s).subs(s, smin))) == 0
assert simplify(together(quad.subs(s, smin) - a**2 / var)) == 0
# stationarity of S - c a^2/var: ln(p1^2/(p0 p2)) = -2 c a^2/var^2 < 0
S = -sum(y * log(y) for y in P)
grad = diff(S - c * a**2 / var, t)
target = -(log(P[1] ** 2) - log(P[0]) - log(P[2])) / 2
num = {t: R(3, 10), U: R(4, 5), c: 2, a: 3}
assert abs((grad - target + c * a**2 / var**2).subs(num).evalf(40)) < 1e-30
assert diff(-c * a**2 / var, t, 2).subs(num) < 0  # strictly concave
assert lnr(R(1, 4)) == -R(1, 4)  # control

# ---- second round ----
from itertools import product as iproduct
from math import factorial, floor, prod
from sympy import floor as sfloor

# a finite two-level bath exchanges only multiples of its quantum: it cannot be probed at all gaps
levels_bath = {j for j in range(-8, 9)}  # in units of delta
assert sqrt(2) not in levels_bath
# a replacement countermodel for the ratio premise: k_ab/k_ba = phi(E_b)/phi(E_a), all real energies
phi = lambda e: R(1, 1 + e * e)
ea, eb, ec = R(0), R(1), R(3)
ratio = lambda a_, b_: phi(b_) / phi(a_)
assert ratio(ea, eb) * ratio(eb, ec) * ratio(ec, ea) == 1  # detailed balance
assert ratio(0, 1) != ratio(1, 2)  # not a function of the gap
assert phi(1) / phi(0) != phi(2) / phi(1)  # not exponential

# finite spectrum: a density may vanish on some levels, and then passes without being exponential
lv3, w3 = [0, 1, 2], [1, 0, 0]
seen = {}
for occ in iproduct(range(3), repeat=2):
    tot = sum(lv3[i] for i in occ)
    val = prod(w3[i] for i in occ)
    assert seen.setdefault(tot, val) == val

# infinitely many levels, r = 2, yet normalizability forces the exponential:
# levels 0, 1 and k + frac(+-k! sqrt2); ln w = -beta n - gamma b for E = n + b sqrt2
beta_, gamma_ = symbols("beta gamma")
for k_ in (2, 3, 4):
    for sign in (1, -1):
        bb = sign * factorial(k_)
        nn = k_ - int(sfloor(bb * sqrt(2)))
        En_ = nn + bb * sqrt(2)
        assert k_ <= En_.evalf(30) < k_ + 1
        assert expand(-beta_ * nn - gamma_ * bb - (-beta_ * En_ + bb * (beta_ * sqrt(2) - gamma_))) == 0
# so unless gamma = beta sqrt2, one sign branch grows like exp(k! |delta|) and the sum diverges
print("PASS R238 review")
