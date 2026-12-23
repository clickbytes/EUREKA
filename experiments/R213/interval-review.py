"""Exact rational controls for R213's variable-box share interval."""
from fractions import Fraction as F


def capacity(xs, r):
    """Solve sum(max(r, C/X_i)) = 1 + (n-1)r by the closed form."""
    xs = sorted(map(F, xs))
    n = len(xs)
    W = 1 + (n - 1) * r
    return min((1 + (k - 1) * r) / sum((1 / x for x in xs[:k]), F(0))
               for k in range(1, n + 1))


def share_interval(lower, upper, r):
    lower, upper = tuple(map(F, lower)), tuple(map(F, upper))
    assert len(lower) == len(upper) >= 2 and 0 < r < 1
    assert all(0 < lo <= hi for lo, hi in zip(lower, upper))
    n = len(lower)
    cl, ch = capacity(lower, r), capacity(upper, r)
    largest = sorted(lower, reverse=True)
    low = max([cl, r * max(lower)] + [
        r * sum(largest[:p]) - (p - 1) * ch for p in range(2, n + 1)
    ])
    high = r * sum(upper) + (1 - r) * max(upper)
    return low, high, cl, ch


def test_exact_degenerate_boxes():
    # n=2: exact ratios 2,3, r=1/2. Strict feasible interval is (9/5, 4).
    lo, hi, cl, ch = share_interval((2, 3), (2, 3), F(1, 2))
    assert (lo, hi, cl, ch) == (F(9, 5), F(4), F(9, 5), F(9, 5))
    # Interior construction: w=(9/10,3/5), z_i=x_i*w_i. As c increases to 9/5, u approaches the excluded lower edge; c=7/5 gives an interior point.
    w1, w2, c = F(9, 10), F(3, 5), F(7, 5)
    z1, z2 = 2 * w1, 3 * w2
    u = z1 + z2 - c
    assert w1 + w2 == F(3, 2) and u == F(11, 5)
    assert w1 > F(1, 2) and w2 > F(1, 2) and z1 > c and z2 > c
    assert lo < u < hi

    # n=3, all constituent ratio boxes equal {1}, r=1/2.
    # C_l=C_H=2/3 and the exact feasible union interval is (2/3, 2).
    lo, hi, cl, ch = share_interval((1, 1, 1), (1, 1, 1), F(1, 2))
    assert (lo, hi, cl, ch) == (F(2, 3), F(2), F(2, 3), F(2, 3))
    w = (F(2, 3),) * 3
    c = F(1, 2)
    z = w
    u = sum(z) - 2 * c
    assert sum(w) == 2 and all(x > F(1, 2) for x in w)
    assert all(x > c for x in z) and lo < u < hi


def test_capacity_ties_and_box_order():
    r = F(2, 5)
    # Identical X values: all active-set formulas tie at the correct root.
    assert capacity((3, 3, 3), r) == F(9, 5)  # unique minimum at k=n for r<1
    # Permuting constituent intervals must leave the result unchanged.
    a = share_interval((1, 2, 4), (5, 6, 8), r)
    b = share_interval((4, 1, 2), (8, 5, 6), r)
    assert a == b


def test_strict_union_box_edges():
    lo, hi, *_ = share_interval((1, 1, 1), (1, 1, 1), F(1, 2))
    # Feasibility against a closed union box is low < H_u and high > l_u.
    assert not (lo < lo) and not (hi > hi)
    assert lo < F(1) < hi
    assert not (hi > F(2))


if __name__ == '__main__':
    test_exact_degenerate_boxes()
    test_capacity_ties_and_box_order()
    test_strict_union_box_edges()
    print('PASS R213 exact interval controls: degenerate n=2 and n=3 boxes')
    print('PASS R213 capacity ties and constituent permutation')
    print('PASS R213 open union-interval endpoint tests')


def test_measured_intersection():
    # Exact n=2 ratios recover R212's strict measured-share interval.
    from pathlib import Path
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from share import share_interval as measured_interval

    got = measured_interval(
        ((2, 2), (3, 3)), (F(9, 2), F(9, 2)),
        (F(1, 4), F(1, 4)),
    )
    assert (got.low, got.high, got.low_closed, got.high_closed) == (
        F(6, 7), F(10, 11), False, False)
    assert not got.contains(F(6, 7))
    assert got.contains(F(8, 9))
    assert not got.contains(F(10, 11))

    # Degenerate equal-ratio case, h=2: u=1-r and strict exclusivity
    # requires r<1/3. Both this boundary and r=0 are excluded.
    got = measured_interval(((1, 1), (1, 1)), (F(2, 3), 1), (2, 2))
    assert (got.low, got.high, got.low_closed, got.high_closed) == (
        F(0), F(1, 3), False, False)
    assert got.contains(F(1, 4))
    assert not got.contains(F(1, 3))
    print('PASS R213 measured-h exact reduction and open endpoints')


if __name__ == '__main__':
    test_measured_intersection()
