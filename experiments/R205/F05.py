"""E-017. Exhaustive signed-edge controls over finite configuration sets."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product


def spectrum(edges, offset=0):
    return Counter(offset + sum(k*s[i]*s[j] for (i, j), k in edges.items())
                   for bits in product((-1, 1), repeat=4) for s in [(1, *bits)])


def moments(levels):
    count = sum(levels.values())
    mean = sum(Q(x*f, count) for x, f in levels.items())
    return (mean, *(sum(f*(x-mean)**k for x, f in levels.items())/count for k in (2, 3)))


def check(edges, offset=0):
    triangles = sum(edges.get((i, j), 0)*edges.get((i, k), 0)*edges.get((j, k), 0)
                    for i, j, k in combinations(range(5), 3))
    levels = spectrum(edges, offset)
    assert moments(levels) == (offset, sum(k*k for k in edges.values()), 6*triangles)
    return levels


triangle = {(0, 1): 2, (0, 2): -3, (1, 2): 5}
assert moments(check(triangle, 7)) == (7, 38, -180)
assert check({}, 7) == Counter({7: 16})
cancel = {(0, 1): 1, (0, 2): 1, (1, 2): 1, (0, 3): 1, (1, 3): -1}
assert moments(check(cancel)) == (0, 5, 0)
cycle = [(0, 1), (1, 2), (2, 3), (0, 3)]
one = check({(0, 1): 2})
four = check(dict.fromkeys(cycle, 1))
assert one == Counter({-2: 8, 2: 8})
assert four == Counter({-4: 2, 0: 12, 4: 2})
assert moments(one) == moments(four) == (0, 4, 0)
assert moments(Counter(four.keys()))[1] == Q(32, 3)

positive = dict(zip(cycle+[(0, 4)], (1, 2, 4, 8, 16)))
negative = {**positive, (0, 1): -1}
plus, minus = check(positive), check(negative)
assert len(plus) == len(minus) == 16
assert moments(plus) == moments(minus) == (0, 341, 0)
assert (max(plus), max(minus)) == (31, 29)
for signs in product((-1, 1), repeat=5):
    switched = {(i, j): signs[i]*signs[j]*k for (i, j), k in negative.items()}
    assert spectrum(switched) == minus
star = {(0, i+1): 2**i for i in range(4)}
path = {(i, i+1): 2**i for i in range(4)}
assert check(star) == check(path) == Counter(range(-15, 16, 2))

# Expand the signed rational graph back into bit coefficients and swap reference.
edges = {key: Q(value, 3) for key, value in (triangle | {(1, 4): 7, (2, 3): -9}).items()}
C = Q(13, 7)
c0 = C+sum(edges.values())
gaps = {i: -2*sum(k for pair, k in edges.items() if i in pair) for i in range(1, 5)}
J = {pair: -4*k for pair, k in edges.items() if 0 not in pair}
assert c0+sum(gaps.values())/2-sum(J.values())/4 == C
for bits in product((0, 1), repeat=4):
    z = (0, *bits)
    s = tuple(1-2*x for x in z)
    energy = c0+sum(gaps[i]*z[i] for i in gaps)-sum(k*z[i]*z[j] for (i, j), k in J.items())
    assert energy == C+sum(k*s[i]*s[j] for (i, j), k in edges.items())
    for ref in range(1, 5):
        reading = (0, *(z[i] if i == ref else z[i] ^ z[ref] for i in range(1, 5)))
        swap = list(range(5))
        swap[0], swap[ref] = ref, 0
        assert tuple(1-2*x for x in reading) == tuple(s[i]*s[ref] for i in swap)
check(edges, C)
print("PASS F05 signed triangles, degeneracy, switch invariance, distinct levels and tree ambiguity")
