"""E-002. Exact finite witnesses and open-target endpoint algebra."""
from fractions import Fraction as Q
import sympy as sp


def factors(rows):
    by_record = {}
    for record, value in rows:
        if by_record.setdefault(record, value) != value:
            return False
    return True


def decision(values):
    if not values:
        return None
    low, high = min(values), max(values)
    return (low+high)*Q(1, 2), (high-low)*Q(1, 2)


half = Q(1, 2)
states = [(half, half), (Q(0), Q(1)), (Q(1), Q(0))]
rows = [((a+b)/2, (a*a+b*b)/2) for a, b in states]
assert not factors(rows)
assert factors([((r, a), y) for (a, b), (r, y) in zip(states, rows)])
assert decision([y for r, y in rows]) == (Q(3, 8), Q(1, 8))
assert decision([]) is None
assert decision([3, 3]) == (3, 0)
assert decision([0, 1]) == (half, half)
assert min(max(abs(y-t) for y in (0, 1)) for t in (0, 1)) == 1

r, d = sp.symbols("r d", real=True)
assert sp.expand(((r+d)**2+(r-d)**2)/2-r**2-d**2) == 0
assert sp.diff(2*r**2, r) == 4*r
assert sp.expand(sp.diff(r**2+(1-r)**2, r)) == 4*r-2
# Endpoints of the allowed noisy bin mean range [1/4, 3/4].
for a, b, expected in ((Q(1, 4), Q(1, 4), Q(1, 16)), (1, half, Q(5, 8))):
    assert (a*a+b*b)/2 == expected
assert decision([Q(1, 16), Q(5, 8)]) == (Q(11, 32), Q(9, 32))

n = sp.symbols("n", integer=True, positive=True)
for y in (1/n, 1-1/n):
    assert sp.limit(abs(y-sp.S.Half), n, sp.oo) == sp.S.Half
for s, risk in [(0, 0), (2, 0), (1, 1)]:
    assert decision([y for y in (0, 2) if abs(y-s) <= 1])[1] == risk
assert decision([0, 2])[1] == 1
print("R203/F02 fibres, bounded minimax, bin limits and missing midpoint PASS")
