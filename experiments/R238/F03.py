"""R238/F03: exact checks of the entropy route."""
from sympy import Matrix, Rational as R, log, symbols, solve, simplify, diff

H = lambda p: -sum(x * log(x) for x in p if x != 0)
T2 = lambda p: 1 - sum(x * x for x in p)
R2 = lambda p: -log(sum(x * x for x in p))

# maximizer of T2 with levels 0,1,2 and mean 3/4
t = symbols("t")  # p1 = t; constraints fix the others
p = [1 - t - (R(3, 4) - t) / 2, t, (R(3, 4) - t) / 2]
t0 = solve(diff(T2(p), t), t)[0]
best = [x.subs(t, t0) for x in p]
assert best == [R(11, 24), R(8, 24), R(5, 24)] and diff(T2(p), t, 2) < 0
assert best[1] ** 2 != best[0] * best[2]
assert best[1] + 2 * best[2] == R(3, 4)

# two bits with both marginals P(1)=1/4: p11 = t
tab = [R(1, 2) + t, R(1, 4) - t, R(1, 4) - t, t]
assert sum(tab) == 1 and tab[2] + tab[3] == R(1, 4) and tab[1] + tab[3] == R(1, 4)
F = T2(tab)
assert diff(F, t, 2) < 0 and diff(F, t).subs(t, 0) == 0  # max at t=0
prodt = [x.subs(t, R(1, 16)) for x in tab]
assert prodt == [R(9, 16), R(3, 16), R(3, 16), R(1, 16)]
assert sum(x * x for x in prodt) == R(25, 64) > sum(x.subs(t, 0) ** 2 for x in tab) == R(3, 8)
# control: Shannon picks the product
assert simplify(diff(H(tab), t).subs(t, R(1, 16)).expand(force=True)) == 0 or abs(diff(H(tab), t).subs(t, R(1, 16)).evalf(40)) < 1e-30

# chain rule
table = [[R(1, 2), 0], [R(1, 4), R(1, 4)]]
joint = [x for row in table for x in row]
def chain(S):
    out = 0
    marg = [sum(row) for row in table]
    out = S(marg)
    for m, row in zip(marg, table):
        out += m * S([x / m for x in row])
    return out
assert abs((H(joint) - chain(H)).evalf(40)) < 1e-30
assert (R2(joint) - chain(R2)).evalf() < -0.05
# Tsallis pseudo-additivity and Renyi additivity
a, b = [R(1, 3), R(2, 3)], [R(1, 5), R(4, 5)]
ab = [x * y for x in a for y in b]
assert T2(ab) == T2(a) + T2(b) - T2(a) * T2(b)
assert sum(x * x for x in ab) == sum(x * x for x in a) * sum(x * x for x in b)
# vertex maximizes -H: compare with an interior point of the same mean
v = [R(5, 8), 0, R(3, 8)]
w = [R(1, 4), R(3, 4), 0]  # the other vertex; it maximizes -H
assert v[1] + 2 * v[2] == R(3, 4) == w[1] + 2 * w[2]
assert (-H(w) - (-H(v))).evalf() > 0 and (-H(w) - (-H(best))).evalf() > 0
# derivation term: minimum of sum d_i^2/p_i with sum d=0, sum i d=a is a^2/V
from sympy import symbols as sy
t_, U, a_ = sy("t U a")
pp = [1 - U / 2 - t_ / 2, t_, (U - t_) / 2]
V = 2 * U - t_ - U**2
dd = [pp[i] * (i - U) * a_ / V for i in range(3)]
assert simplify(sum(dd)) == 0 and simplify(dd[1] + 2 * dd[2] - a_) == 0
assert simplify(sum(dd[i] ** 2 / pp[i] for i in range(3)) - a_**2 / V) == 0
assert simplify(dd[1] - a_ * t_ * (1 - U) / V) == 0
assert simplify(diff(-a_**2 / V, t_) + a_**2 / V**2) == 0
print("PASS F03")
