"""R238/F02: exact checks of the composition route."""
from itertools import combinations_with_replacement, product
from sympy import Matrix, Rational as R, sqrt, symbols, simplify, expand, nsimplify

def relations(levels, n):
    """differences of occupation vectors of n copies with equal total energy"""
    seen, rows = {}, []
    for c in combinations_with_replacement(range(len(levels)), n):
        occ = [c.count(i) for i in range(len(levels))]
        tot = expand(sum(levels[i] for i in c))
        if tot in seen:
            rows.append([a - b for a, b in zip(occ, seen[tot])])
        else:
            seen[tot] = occ
    return rows

def free(levels, n):
    rows = relations(levels, n)
    return len(levels) - (Matrix(rows).rank() if rows else 0)

assert all(free([0, 1, sqrt(2)], n) == 3 for n in range(1, 9))  # r=2
assert free([0, 1, 3], 2) == 3 and free([0, 1, 3], 3) == 2       # finite n matters
assert free([0, 1, 2], 2) == 2
assert free([0, 1, 2, sqrt(2), 1 + sqrt(2)], 6) == 3             # 1+r
assert [2, -3, 1] in relations([0, 1, 3], 3) or [-2, 3, -1] in relations([0, 1, 3], 3)

# two systems: gaps 1 and 2
def totals(n1, g1, n2, g2):
    return [i * g1 + j * g2 for i in range(n1 + 1) for j in range(n2 + 1)]
assert len(set(totals(1, 1, 1, 2))) == 4
assert len(set(totals(2, 1, 1, 2))) < 6
assert len(set(totals(8, 1, 8, sqrt(2)))) == 81

# non-additive composite energy gives a power law
a, b, l = symbols("a b l", positive=True)
tot = a + b + l * a * b
assert simplify((1 + l * a) * (1 + l * b) - (1 + l * tot)) == 0
# FAC dropped: marginal of (1+a+b)^-4 is (1+a)^-3/3, not exponential
from sympy import integrate, oo, diff, log
marg = integrate((1 + a + b) ** -4, (b, 0, oo))
assert simplify(marg - (1 + a) ** -3 / 3) == 0
assert diff(log((1 + a) ** -3), a, 2) != 0
# control: the exponential passes
assert diff(log(R(1, 3) ** a), a, 2) == 0
# discrete levels 0,1,2: w=(1,0,0) passes the two-copy test
w = (1, 0, 0)
tot = {}
for i, j in product(range(3), repeat=2):
    tot.setdefault(i + j, set()).add(w[i] * w[j])
assert all(len(v) == 1 for v in tot.values())
print("PASS F02")
