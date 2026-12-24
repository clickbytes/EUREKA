"""R270/F03: two systems. Exact checks."""
from fractions import Fraction as Q
from itertools import product

import mpmath as mp

A = (Q(3, 4), Q(1, 4))      # gap 1
B = (Q(8, 9), Q(1, 9))      # gap 2
# Joint state of one copy each is passive.
joint = sorted((i * 1 + j * 2, A[i] * B[j]) for i in range(2) for j in range(2))
assert all(x[1] >= y[1] for x, y in zip(joint, joint[1:]))
assert [e for e, _ in joint] == [0, 1, 2, 3]
# Unequal temperature: beta_A = ln 3, beta_B = ln 8 / 2, since 3**2 != 8.
assert 3**2 != 8


def active(n, k, a=A, b=B, gap_b=2):
    """Any pair of states of n copies of A and k of B with inverted populations."""
    states = [(i + gap_b * j,
               a[0] ** (n - i) * a[1] ** i * b[0] ** (k - j) * b[1] ** j)
              for i in range(n + 1) for j in range(k + 1)]
    return any(e < f and x < y for e, x in states for f, y in states)


assert active(19, 10)
assert not active(18, 10) and not active(19, 9)
assert not any(active(n, k) for n in range(1, 19) for k in range(1, 19))
assert 3**19 > 8**10 and 19 < 20
# The swap that draws the work: |19 x A excited> (energy 19) with |10 x B excited> (20).
low = A[1] ** 19 * B[0] ** 10
high = A[0] ** 19 * B[1] ** 10
assert (20 - 19) * (high - low) > 0
# Each system alone is completely passive (two levels): control.
assert not any(active(n, 0) for n in range(1, 25))
assert not any(active(0, k) for k in range(1, 25))
# Equal temperature control: beta = ln 3 for gap 1 gives ratio 1/9 for gap 2.
C = (Q(9, 10), Q(1, 10))
assert not any(active(n, k, b=C) for n in range(1, 13) for k in range(1, 13))
# For every N an unequal pair passes N copies of each and fails with more.
for N in range(1, 9):
    a = (Q(2**N, 2**N + 1), Q(1, 2**N + 1))
    b = (Q(2 ** (N + 1), 2 ** (N + 1) + 1), Q(1, 2 ** (N + 1) + 1))
    assert not active(N, N, a, b, gap_b=1)
    assert active(N + 2, N + 1, a, b, gap_b=1)

# A correlated joint state: complete passivity forces a product above the ground space.
joint_state = {(0, 0): Q(5, 8), (0, 1): Q(1, 8), (1, 0): Q(1, 8), (1, 1): Q(1, 8)}
assert joint_state[0, 0] * joint_state[1, 1] != joint_state[0, 1] * joint_state[1, 0]


def pair_passive(state, n):
    cells = [(0, 0), (0, 1), (1, 0), (1, 1)]
    st = []
    for s in product(cells, repeat=n):
        w = Q(1)
        for c in s:
            w *= state[c]
        st.append((sum(i + j for i, j in s), w))
    by = {}
    for e, w in st:
        lo, hi = by.get(e, (w, w))
        by[e] = (min(lo, w), max(hi, w))
    return all(by[x][0] >= by[y][1] for x, y in zip(sorted(by), sorted(by)[1:]))


assert pair_passive(joint_state, 1)
assert not all(pair_passive(joint_state, n) for n in range(2, 7))

# Formal model for the energies of A and B not adding: H = sum H_A + (beta_B/beta_A) sum H_B.
# Copies of each kind still add.
mp.mp.dps = 60
scale = (mp.log(8) / 2) / mp.log(3)


def no_work_joined(n, k, factor):
    st = sorted((i + factor * 2 * j, A[0] ** (n - i) * A[1] ** i * B[0] ** (k - j) * B[1] ** j)
                for i in range(n + 1) for j in range(k + 1))
    return all(x[1] >= y[1] for x, y in zip(st, st[1:]))


assert no_work_joined(19, 10, scale) and no_work_joined(25, 25, scale)
assert not no_work_joined(19, 10, 1)                             # added energies: work
print("PASS F03")
