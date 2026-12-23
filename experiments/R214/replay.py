"""Finite witness challenge using explicit rows and a second pair solver."""
from fractions import Fraction as Q
from itertools import product
from masks import bounds, construct
from incidence import pair_ratio_feasible


def challenge():
    for k in (2, 3):
        windows = ((0, 3, 4), (1, 3, 5), (2, 4, 5)) if k == 2 else ((0, 3), (1, 3), (2, 3))
        passed, rejected = 0, 0
        for x in product(map(Q, range(1, 5)), repeat=3):
            lower, upper = bounds(x, k)
            rev = tuple(1/t for t in x)
            assert bounds(rev, k) == (1/upper, 1/lower)
            assert construct(x, lower, k) is None and construct(x, upper, k) is None
            for n in range(1, 97):
                u = Q(n, 8)
                expected = lower < u < upper
                if k == 2:
                    assert pair_ratio_feasible(x, u) == expected
                for local, target in [(x, u), (rev, 1/u)]:
                    pairs = construct(local, target, k)
                    assert (pairs is not None) == expected
                    if pairs is None:
                        continue
                    assert min(min(row) for row in pairs) > 0
                    for mask, ratio in zip((*windows, range(len(pairs))), (*local, target), strict=True):
                        a, b = [sum(pairs[i][c] for i in mask) for c in (0, 1)]
                        assert b == a * ratio
                if expected:
                    passed += 1
                else:
                    rejected += 1
        print("PASS k =", k, "accepted", passed, "rejected", rejected, "plus reciprocal checks")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    challenge()
