"""R242/F01: exact checks of the classical route. Heats are positive into the engine."""
from sympy import Rational as R, ceiling, floor, sqrt, symbols, simplify

h, c = symbols("h c")
r = R(3, 5)
# the composite m*A + n*R(reversed) + dissipation gives a pure upward transfer iff x>0
def witness(Qh, Qc, r):
    x = Qc + r * Qh
    assert x > 0
    lo, hi = -Qc / r, (Qh + Qc) / (1 - r)      # open-closed interval for t=n/m
    assert lo < hi
    m = 1
    while floor(m * hi) <= m * lo:
        m += 1
    n = floor(m * hi)
    y = m * Qc + n * r                          # cold heat into the composite
    w = m * (Qh + Qc) - n * (1 - r)             # work left over
    hot = m * Qh - n
    assert y > 0 and w >= 0 and hot + y == w
    assert hot - w == -y                        # after dumping w into the hot bath
    return m, n

for Qh, Qc in [(R(1), R(-1, 2)), (R(1), R(-1, 10)), (R(-1), R(7, 10)), (R(0), R(1)),
               (sqrt(2), -sqrt(2) / 4)]:
    witness(Qh, Qc, r)
# negative control: a cycle obeying the inequality gives an empty interval
for Qh, Qc in [(R(1), R(-3, 5)), (R(1), R(-4, 5))]:
    assert not (-Qc / r < (Qh + Qc) / (1 - r))

def dot(a, v):
    return sum(x * y for x, y in zip(a, v))

# three baths (cold,middle,hot) = indices 0,1,2: no reversible engine
cond = [(0, -1, 1), (-1, 1, 0)]
diss = [(-1, 0, 0), (0, -1, 0), (0, 0, -1)]
E32 = (0, R(-3, 4), 1)
E21 = (R(-3, 4), 1, 0)
E31 = (R(-1, 2), 0, 1)
gens = cond + diss + [E32, E21, E31]
certs = [(16, 12, 8), (24, 12, 9)]
for a in certs:
    assert a[0] > a[1] > a[2] >= 0
    assert all(dot(a, g) <= 0 for g in gens)    # Clausius holds
# attained minima of rejected heat: r31=1/2, r21=3/4, r32=3/4
assert dot((16, 12, 8), (R(-1, 2), 0, 1)) == 0
assert dot((16, 12, 8), (R(-3, 4), 1, 0)) == 0
assert dot((24, 12, 9), (0, R(-3, 4), 1)) == 0
assert R(1, 2) != R(3, 4) * R(3, 4)             # no temperature function
for g in (E32, E21, E31):                       # no engine can be reversed
    assert any(dot(a, [-v for v in g]) > 0 for a in certs)

# no-dissipation countermodel, heats (hot, cold)
G = [(1, -1), (-1, 2), (1, -2)]
al, be, ga, s = symbols("alpha beta gamma s")
x = [al * G[0][i] + be * G[1][i] + ga * G[2][i] for i in (0, 1)]
assert simplify(x[0] + x[1] - (be - ga)) == 0   # zero work forces beta=gamma
assert simplify(x[0].subs(ga, be) - al) == 0    # hot heat = alpha >= 0: never upward
assert tuple(G[0][i] + G[1][i] for i in (0, 1)) == (0, 1)   # work from the cold bath alone
assert all(dot((-2, -1), g) <= 0 for g in G)    # it is a negative-temperature world
# first-law countermodel: the heat vector of A is that of the reversible engine
ah, ac = 1, 2
assert dot((ah, ac), (1, R(-1, 2))) == 0 and 1 > 1 - R(1, 2)
print("PASS F01")
