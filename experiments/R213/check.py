"""Reproduce the exact multi-window controls. No data or simulation."""
from fractions import Fraction as Q
from pathlib import Path
import subprocess
import sys

import sympy as sp

from common import interval_fit, threshold, vertex
from share import share_interval
from overlap import Interval, projected_share, threshold as pair_threshold

HERE = Path(__file__).resolve().parent


def fixed(x):
    return x, x


def points(xs):
    return [fixed(x) for x in xs]


def check_pair_reduction():
    for a, b, u, h in ((2, 3, 4, 1), (2, 3, Q(9, 2), 1), (2, 3, 1, 4),
                       (2, 2, 3, Q(1, 2)), (1, 1, 4, 4), (2, 2, 2, 2)):
        assert threshold([a, b], u, h) == pair_threshold((a, b, u, h))
    fixtures = [
        [(1, 2), (3, 4), (4, 5), (1, 2)],
        [(2, 2), (3, 3), (Q(9, 2), Q(9, 2)), (Q(1, 4), Q(1, 4))],
        [(2, 3), (2, 3), (3, 3), (1, 1)],
        [(2, 2), (2, 2), (3, 3), (Q(1, 2), Q(1, 2))],
        [(1, 2), (1, 2), (4, 5), (1, 1)],
    ]
    for boxes in fixtures:
        assert share_interval(boxes[:2], boxes[2]) == projected_share(boxes[:3])
        assert share_interval(boxes[:2], boxes[2], boxes[3]) == projected_share(boxes)
    print("PASS P103 reduction and independent linear elimination, including attained singletons")


def check_mixed_contact():
    xs = [1, 4, 4]
    u, h = 6, 2
    exact = (1+sp.sqrt(97))/8
    for ratios, target, shared in ((xs, u, h), (xs[::-1], u, h),
                                   ([3*x for x in xs], 3*u, 3*h),
                                   ([1/Q(x) for x in xs], Q(1, u), Q(1, h))):
        limit, attained = threshold(ratios, target, shared)
        assert sp.simplify(limit-exact) == 0 and not attained
    assert 1 < exact < 2 and sp.simplify(4*exact**2-exact-6) == 0
    assert 4*exact < 6
    # Multiply every ratio band by q to work with rational endpoints x, K*x.
    for K, fits in [(Q(13, 10), False), (Q(7, 5), True), (Q(2), True)]:
        bounds = [(x, K*x) for x in xs]
        assert interval_fit(bounds, (u, K*u), (h, K*h)) == fits
        assert (share_interval(bounds, (u, K*u), (h, K*h)) is not None) == fits
    # K=2 is a simultaneous breakpoint h/K=x_i here. Equality still fails.
    assert threshold([1, 1, 2], 4, 2) == (2, False)
    assert threshold([1, 1, 1], 4, 4) == (4, True)
    assert threshold([2, 2, 2], 3, 1) == (1, True)
    assert threshold([3, 3, 3], 3, 3) == (1, True)
    print("PASS quadratic contact, strict and tied breakpoints, permutation, scale and exchange")


def check_share():
    boxes = points([1, 4, 4])
    assert share_interval(boxes, fixed(6)) == Interval(Q(2, 5), Q(7, 8), False, False)
    assert share_interval(boxes, fixed(6), fixed(1)) == Interval(Q(2, 3), Q(5, 6), False, False)
    assert share_interval(boxes, fixed(6), (1, 2)) == Interval(Q(2, 3), Q(7, 8), False, False)
    assert share_interval(boxes, fixed(6), fixed(2)) is None
    assert vertex([1, 4, 4], Q(8, 7)) == 6
    assert share_interval(boxes, fixed(6), fixed(Q(8, 7))) is None
    assert share_interval([(2, 3)]*3, fixed(3), fixed(1)) == Interval(0, Q(1, 2), False, True)
    assert share_interval([(2, 3)]*3, fixed(4), fixed(1)) == Interval(Q(1, 4), 1, True, False)
    assert share_interval([(2, 2)]*3, fixed(3), fixed(1)) == Interval(Q(1, 2), Q(1, 2), True, True)
    # Raising the upper bound of a small channel can lower the attainable union.
    raised = [(Q(1, 2), 1), (8, 8), (8, 8)]
    assert share_interval(raised, fixed(1)).contains(Q(1, 10))
    assert not share_interval(points([Q(1, 2), 8, 8]), fixed(1)).contains(Q(1, 10))
    # Closed contact at an arbitrary number of identical ratio intervals.
    assert share_interval([(2, 2)]*7, fixed(4), fixed(1)) == Interval(Q(1, 3), Q(1, 3), True, True)
    print("PASS hidden and measured shares, variable intervals, nonmonotone lower limit and n=7")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run these checks with Python assertions enabled")
    check_pair_reduction()
    check_mixed_contact()
    check_share()
    for filename in ("hull-review.py", "threshold-review.py", "share-review.py", "interval-review.py"):
        subprocess.run([sys.executable, HERE / filename], check=True)
