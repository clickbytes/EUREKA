"""R270/F02: many copies. Exact checks of activation and of the countermodels."""
from fractions import Fraction as Q
from itertools import product
from math import factorial

import mpmath as mp


def classes(E, p, n):
    """(energy, weight) for every occupation type of n copies."""
    d = len(E)
    for occ in product(range(n + 1), repeat=d):
        if sum(occ) == n:
            w = Q(1)
            for k, q in zip(occ, p):
                w *= q**k
            yield sum(k * e for k, e in zip(occ, E)), w, occ


def passive(E, p, n):
    by = {}
    for e, w, _ in classes(E, p, n):
        lo, hi = by.get(e, (w, w))
        by[e] = (min(lo, w), max(hi, w))
    levels = sorted(by)
    return all(by[a][0] >= by[b][1] for a, b in zip(levels, levels[1:]))


E = (0, 1, 2)
p = (Q(4, 8), Q(3, 8), Q(1, 8))
assert passive(E, p, 1) and passive(E, p, 2) and not passive(E, p, 3)
low = p[0] * p[0] * p[2]      # |002>, energy 2
high = p[1] ** 3              # |111>, energy 3
assert low == Q(16, 512) and high == Q(27, 512)
assert (3 - 2) * (high - low) == Q(11, 512) > 0      # work of one swap

# For each fixed n there is a non-thermal state passive for n copies.
r = Q(1, 2)
for n in range(1, 9):
    eps = Q(1, 2 * n)
    assert (1 + eps) ** n <= 1 / r
    raw = (Q(1), r * (1 + eps), r * r)
    s = tuple(x / sum(raw) for x in raw)
    assert s[1] * s[1] != s[0] * s[2]                  # not thermal
    assert passive(E, s, n)
# ... and it is activated by enough copies.
raw = (Q(1), r * Q(3, 2), r * r)
s = tuple(x / sum(raw) for x in raw)
assert any(not passive(E, s, n) for n in range(2, 12))


def first_active(E, p, nmax=40):
    return next((n for n in range(1, nmax) if not passive(E, p, n)), None)


# Thermal states stay passive (control).
t = (Q(4, 7), Q(2, 7), Q(1, 7))
assert first_active(E, t, 12) is None
# Unequal populations inside a degenerate level, with a level above: activated.
assert first_active((0, 0, 1), (Q(5, 10), Q(3, 10), Q(2, 10))) is not None
# An empty level while an excited level is populated: activated.
assert first_active((0, 1, 3), (Q(2, 3), Q(1, 3), Q(0))) is not None
# Degenerate ground space, non-uniform, nothing above: completely passive.
g = (Q(2, 3), Q(1, 3), Q(0))
assert first_active((0, 0, 1), g, 10) is None
assert g[0] != g[1]                                     # not exp(-beta H)/Z
# Uniform state (beta = 0) is completely passive.
assert first_active(E, (Q(1, 3),) * 3, 10) is None

# Independence is needed: a mixture of two thermal product states.
a = (Q(4, 7), Q(2, 7), Q(1, 7))
b = (Q(16, 21), Q(4, 21), Q(1, 21))
marg = tuple((x + y) / 2 for x, y in zip(a, b))
assert marg == (Q(28, 42), Q(10, 42), Q(4, 42))
assert marg[1] * marg[1] != marg[0] * marg[2]           # marginal not thermal
assert first_active(E, marg) is not None                # copies of marginal: active
for n in range(1, 9):                                    # correlated copies: passive
    joint = {}
    for (e, wa, _), (_, wb, _) in zip(classes(E, a, n), classes(E, b, n)):
        joint.setdefault(e, set()).add((wa + wb) / 2)
    lv = sorted(joint)
    assert all(min(joint[x]) >= max(joint[y]) for x, y in zip(lv, lv[1:]))
    total = sum(factorial(n) // (factorial(o[0]) * factorial(o[1]) * factorial(o[2]))
                * (wa + wb) / 2
                for (_, wa, o), (_, wb, _) in zip(classes(E, a, n), classes(E, b, n)))
    assert total == 1

# Additive energies are needed. Joined energy H_n = (sum of K)**2, K = -ln p > 0.
mp.mp.dps = 60
K = [-mp.log(mp.mpf(x.numerator) / x.denominator) for x in p]


def no_work(n, energy):
    """Weights must not increase with the given energy of each occupation type."""
    st = sorted((energy(occ), w) for _, w, occ in classes(E, p, n))
    return all(a[1] >= b[1] for a, b in zip(st, st[1:]))


def joined(occ):
    return sum(k * x for k, x in zip(occ, K)) ** 2


def additive(occ):
    return sum(k * e for k, e in zip(occ, E))


assert all(no_work(n, joined) for n in range(1, 13))
assert not no_work(3, additive)                                  # the added energy fails
assert not no_work(3, lambda occ: -joined(occ))                  # control: reversed order

# Phase space in two disjoint pieces: a motion cannot change the piece of a copy.
c = (Q(3, 4), Q(1, 4))
g = (Q(4, 7), Q(2, 7), Q(1, 7))
cells = [(piece, e, c[piece] * g[e]) for piece in range(2) for e in range(3)]


def passive_cells(n, keep_piece):
    seen = {}
    for s in product(cells, repeat=n):
        w = Q(1)
        for _, _, q in s:
            w *= q
        key = tuple(x[0] for x in s) if keep_piece else None
        lo, hi = seen.setdefault(key, {}).get(sum(x[1] for x in s), (w, w))
        seen[key][sum(x[1] for x in s)] = (min(lo, w), max(hi, w))
    return all(by[a][0] >= by[b][1] for by in seen.values()
               for a, b in zip(sorted(by), sorted(by)[1:]))


assert all(passive_cells(n, True) for n in range(1, 5))
assert not passive_cells(1, False)                               # all maps: work
print("PASS F02")
