"""R240/F05 exact checks: outcome dependence, two CND countermodels, review points, experiment arithmetic."""
from itertools import product
import sympy as sp

r2 = sp.sqrt(2)
I, Z, X = sp.eye(2), sp.diag(1, -1), sp.Matrix([[0, 1], [1, 0]])
kron = sp.kronecker_product
phi = sp.Matrix([1, 0, 0, 1]) / r2
rho = phi * phi.T
A, B = [Z, X], [(Z + X) / r2, (Z - X) / r2]
PM = (1, -1)
proj = lambda M, a: (I + a * M) / 2
born = {(a, b, x, y): sp.radsimp((rho * kron(proj(A[x], a), proj(B[y], b))).trace())
        for a, b, x, y in product(PM, PM, (0, 1), (0, 1))}
pr = {(a, b, x, y): sp.Rational(1 + a * b * (-1) ** (x * y), 4) for a, b, x, y in born}
for (a, b, x, y), v in born.items():
    assert sp.simplify(v - (1 + a * b * (-1) ** (x * y) / r2) / 4) == 0
    assert v > 0                                   # CRT imposes nothing at these settings
# OIN fails, PIN holds, for the Born table.
assert sp.simplify(born[1, 1, 0, 0] - sp.Rational(1, 4)) != 0
for T in (born, pr):
    for a, x, y in product(PM, (0, 1), (0, 1)):
        assert sp.simplify(sum(T[a, b, x, y] for b in PM) - sp.Rational(1, 2)) == 0
    for b, x, y in product(PM, (0, 1), (0, 1)):
        assert sp.simplify(sum(T[a, b, x, y] for a in PM) - sp.Rational(1, 2)) == 0
# CND fails for the replaced table: joint != first side's probability * rule on conditional state.
violated = 0
for a, b, x, y in born:
    Pa = proj(A[x], a)
    cond = sp.zeros(2)
    big = kron(Pa, I) * rho * kron(Pa, I)
    for i in range(2):
        cond += big.extract([2 * i, 2 * i + 1], [2 * i, 2 * i + 1])
    pa = sp.simplify(cond.trace())
    cp = sp.radsimp((cond * proj(B[y], b)).trace() / pa)
    assert sp.simplify(pa * cp - born[a, b, x, y]) == 0    # Born satisfies CND
    violated += sp.simplify(pa * cp - pr[a, b, x, y]) != 0
assert violated == 16
S = lambda T: sp.radsimp(sum((-1) ** (x * y) * a * b * T[a, b, x, y] for a, b, x, y in T))
assert S(born) == 2 * r2 and S(pr) == 4
# No proper set of cells of a CHSH product basis contains phi.
for x, y in product((0, 1), (0, 1)):
    cells = list(product(PM, PM))
    for mask in range(1, 15):
        Pi = sum((kron(proj(A[x], a), proj(B[y], b)) for i, (a, b) in enumerate(cells) if mask >> i & 1), sp.zeros(4))
        assert sp.simplify(Pi * phi - phi) != sp.zeros(4, 1)
# Product state with non-commuting settings on both sides stays at or below 2.
prod = kron(proj(Z, 1), proj(Z, 1))
Sp = sum((-1) ** (x * y) * (prod * kron(A[x], B[y])).trace() for x, y in product((0, 1), (0, 1)))
assert abs(float(sp.N(Sp))) <= 2
# Extension to a third part: the special pair times Born for the rest; groups do not signal.
chi = sp.Matrix([sp.Rational(3, 5), sp.Rational(4, 5)])
pc = {c: (chi.T * proj(Z, c) * chi)[0] for c in PM}
tri = {(a, b, c, x, y): pr[a, b, x, y] * pc[c] for a, b, x, y in pr for c in PM}
for a, c, x in product(PM, PM, (0, 1)):
    assert {sum(tri[a, b, c, x, y] for b in PM) for y in (0, 1)} == {pc[c] / 2}
for a, b, x, y in pr:
    assert sum(tri[a, b, c, x, y] for c in PM) == pr[a, b, x, y]
# A continuous model: P = p + a b h(C) min p (two qubit parts).
def bent(p):
    ea = sum(a * p[a, b] for a, b in p)
    eb = sum(b * p[a, b] for a, b in p)
    C = sp.radsimp(sum(a * b * p[a, b] for a, b in p) - ea * eb)
    h = sp.Max(-1, sp.Min(1, sp.radsimp(r2 * C)))
    return {(a, b): sp.radsimp(p[a, b] + a * b * h * sp.Min(*p.values())) for a, b in p}
# marginals for any table and any h, m
hh, mm = sp.symbols('h m')
assert all(sum(a * b * hh * mm for b in PM) == 0 == sum(a * b * hh * mm for a in PM) for a in PM for b in PM)
for x, y in product((0, 1), (0, 1)):
    t = bent({(a, b): born[a, b, x, y] for a, b in product(PM, PM)})
    assert all(sp.simplify(t[a, b] - pr[a, b, x, y]) == 0 for a, b in t)
q = sp.Rational
for vals in ([q(1, 2), 0, q(1, 4), q(1, 4)], [q(1, 2), q(1, 8), q(1, 8), q(1, 4)], [q(1, 4)] * 4,
             [q(1, 10), q(2, 5), q(3, 10), q(1, 5)]):
    p = dict(zip(product(PM, PM), vals))
    t = bent(p)
    assert all(v >= 0 for v in t.values()) and all(t[k] == 0 for k in p if p[k] == 0)
    assert all(sp.simplify(sum(t[a, b] - p[a, b] for b in PM)) == 0 for a in PM)
    flip = bent({(-a, b): p[a, b] for a, b in p})
    assert all(sp.simplify(flip[-a, b] - t[a, b]) == 0 for a, b in p)
    assert (t == p) == (min(vals) == 0 or len(set(vals)) == 1)    # controls: zero cell, C = 0
# E2: a non-Lueders first measurement reaches 4.
def ket(i, n):
    v = sp.zeros(n, 1); v[i] = 1; return v
Es = {}
for x, y in product((0, 1), (0, 1)):
    Bob = [kron(Z, I), kron(I, Z)][y]
    rho0 = ket(0, 2) * ket(0, 2).T
    total, norm = 0, sp.zeros(2)
    for a in PM:
        for i in (0, 1):
            K = ket(2 * (a == -1) + (a * (-1) ** x == -1), 4) * ket(i, 2).T / r2
            norm += K.T * K
            total += a * (K * rho0 * K.T * Bob).trace()
    assert norm == I
    Es[x, y] = sp.simplify(total)
assert Es[0, 0] + Es[0, 1] + Es[1, 0] - Es[1, 1] == 4
# E1: in the tracial state the product is a probability although E, F do not commute.
E1_, F1_ = proj(Z, 1), proj(X, 1)
assert E1_ * F1_ != F1_ * E1_
assert all((proj(Z, a) * proj(X, b)).trace() / 2 == sp.Rational(1, 4) for a in PM for b in PM)
# Experiment arithmetic.
gap = 2 * r2 - sp.Rational('2.82759')
assert abs(float(gap) - 0.00084) < 5e-6
for s, u in ((2.42, 0.20), (2.221, 0.033), (2.0747, 0.0033), (2.677, 0.006), (2.82759, 0.00051)):
    assert 2 < s - 2 * u and s < float(2 * r2)
print('PASS R240/F05')
