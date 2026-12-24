"""R242 reviewer checks. Independent of the author's scripts. Run from any directory."""
from itertools import permutations, product

from sympy import E, Matrix, N, Rational as R, atan, exp, expand_log, log, pi, sqrt


def pos(x):
    return N(x, 40) > 0


def H(ps):
    return -sum(p * log(p) for p in ps if p)


def zero(x):
    x = expand_log(x, force=True)
    return abs(N(x, 60)) < R(1, 10**40)


# 1. Balance identity with an arbitrary (correlated) start, bits (s,h,c), all sign conventions.
states = list(product((0, 1), repeat=3))
p0 = dict(zip(states, [R(k, 36) for k in (1, 2, 3, 4, 5, 6, 7, 8)]))
image = [states[i] for i in (5, 2, 7, 0, 6, 1, 3, 4)]
p1 = {y: p0[x] for x, y in zip(states, image)}


def marg(p, i):
    return [sum(v for x, v in p.items() if x[i] == b) for b in (0, 1)]


g = {1: [R(2, 3), R(1, 3)], 2: [R(4, 5), R(1, 5)]}
beta = {i: log(g[i][0] / g[i][1]) for i in g}           # unit gap
Q = {i: marg(p0, i)[1] - marg(p1, i)[1] for i in g}     # energy lost by the bath
corr = lambda p: sum(H(marg(p, i)) for i in range(3)) - H(p.values())
rel = lambda p, q: sum(a * log(a / b) for a, b in zip(p, q))
lhs = sum(beta[i] * Q[i] for i in g)
rhs = (H(marg(p1, 0)) - H(marg(p0, 0)) + corr(p0) - corr(p1)
       + sum(rel(marg(p0, i), g[i]) - rel(marg(p1, i), g[i]) for i in g))
assert zero(lhs - rhs)
assert not zero(lhs + rhs)                               # negative control

# 2. Three baths, order (cold, middle, hot): no temperature function without reversal.
dot = lambda a, v: sum(x * y for x, y in zip(a, v))
gens = [(0, -1, 1), (-1, 1, 0), (-1, 0, 0), (0, -1, 0), (0, 0, -1),
        (0, R(-3, 4), 1), (R(-3, 4), 1, 0), (R(-1, 2), 0, 1)]
certs = [(16, 12, 8), (24, 12, 9)]
assert all(a[0] > a[1] > a[2] > 0 and all(dot(a, v) <= 0 for v in gens) for a in certs)
# no nonzero cycle is reversible: every generator is strictly negative on the sum of certificates
total = tuple(x + y for x, y in zip(*certs))
assert all(dot(total, v) < 0 for v in gens)

# 3. A negative hot bath does NOT break W <= (1-beta_h/beta_c) Q_h when beta_c > 0.
bh, bc = -1, 2
for Qh, Qc in product([R(k, 3) for k in range(-6, 7)], repeat=2):
    if bh * Qh + bc * Qc <= 0:
        assert Qh + Qc <= (1 - R(bh, bc)) * Qh
# it does break it when beta_c < 0: beta_h=-2, beta_c=-1, flip the hot bath
assert -2 * 1 + -1 * 0 <= 0 and 1 > (1 - R(-2, -1)) * 1

# 4. Erasing the recorded bit after the swap, with access to the used bath bits,
#    costs H(S|h,c), which is below H(a). It still covers the heat that was reversed.
a, b = R(1, 5), R(1, 3)
pr = lambda p, x: p if x else 1 - p
after = {}
for h, c in product((0, 1), repeat=2):
    s = c
    x = (s, c, h) if s else (s, h, c)
    after[x] = after.get(x, 0) + pr(b, h) * pr(a, c)
hc = {}
for (s, h, c), v in after.items():
    hc[(h, c)] = hc.get((h, c), 0) + v
cond = H(after.values()) - H(hc.values())
assert zero(cond - R(2, 5) * H([R(1, 3), R(2, 3)]))
reversed_heat = R(2, 15) * log(2)
assert pos(H([a, 1 - a]) - cond) and pos(cond - reversed_heat)

# 5. FR18-type shell: one total energy gives no product; marginals are compared entry by entry.
shell = [(i, j) for i, j in product(range(3), repeat=2) if i + j == 2]
joint00 = R(int((0, 0) in shell), len(shell))
pi0 = R(sum(i == 0 for i, _ in shell), len(shell))
pj0 = R(sum(j == 0 for _, j in shell), len(shell))
assert joint00 == 0 and pi0 * pj0 == R(1, 9)

# 6. NMR arithmetic. h*1kHz = 4.135667696 peV.
hnu, J = R(4135667696, 10**9), R(2151, 10)
occ = lambda kT: 1 / (1 + exp(hnu / kT))
pA, pB, al = occ(R(430, 100)), occ(R(366, 100)), R(19, 100)
limit = sqrt(pA * (1 - pA) * pB * (1 - pB))
assert pos(limit - al) and pos(R(20, 100) - limit)       # corner |alpha|=0.20 is not a state
end = atan(2 * al / (pA - pB)) / (pi * J) * 1000
peak = end / 2
assert R(219, 100) < N(end) < R(221, 100) and R(109, 100) < N(peak) < R(111, 100)
# rounded populations of Table SI, +-0.01: the model interval contains 2.1 ms
ends = [N(atan(2 * R(19, 100) / d) / (pi * J) * 1000) for d in (R(2, 100), R(6, 100))]
assert min(ends) < R(21, 10) < max(ends)

# 7. F01: integer repetition plus downward conduction reaches the conic hull in the limit.
#    u = mu*g + c0  gives  n*g + N*c0 + (N-1)*(-u) = u - (N*mu - n)*g.
mu = sqrt(2)
for k in (5, 29, 169):
    n = int(N(k * mu).round())
    assert abs(N(k * mu - n)) < R(1, k)


# Second round.
# 8. The paper's single certificate (hot, middle, cold) = (8, 12, 16) does not give r32 = 3/4:
#    it only shows r32 >= 2/3. The second certificate (9, 12, 24) does.
assert 8 - 12 * R(2, 3) == 0 and R(2, 3) < R(3, 4)
assert 9 - 12 * R(3, 4) == 0
assert all(9 * h - 0 + 12 * m + 24 * c <= 0 for h, m, c in
           [(1, R(-3, 4), 0), (0, 1, R(-3, 4)), (1, 0, R(-1, 2)), (1, -1, 0), (0, 1, -1)])

# 9. Reversibility only in the limit, exact Clausius: r = 1 is not excluded. Cycles, heats
#    (hot, cold): conduction (1,-1), and (-1, 1-1/N), which consumes work 1/N. No cycle
#    consumes a negative amount, so no zero-work combination moves heat up. The bound
#    Q_c + Q_h <= 0 still holds; only r < 1 (a strictly increasing Theta) is lost.
for k in (2, 10, 1000):
    cycles = [(1, -1), (-1, 1 - R(1, k)), (-1, 0), (0, -1)]
    assert all(qh + qc <= 0 for qh, qc in cycles)
    assert all(qh + qc < 0 or qh >= 0 for qh, qc in cycles)

# 10. A consistent inverted qubit at beta_h = -2 (unit gap) still breaks the bound when
#     beta_c = -1: the flip gives W = Q_h > 0 against a negative bound.
pexc = 1 / (1 + exp(-2))
work = 2 * pexc - 1
assert pos(work) and pos(work - (1 - R(-2, -1)) * work)

print("PASS R242 review")
