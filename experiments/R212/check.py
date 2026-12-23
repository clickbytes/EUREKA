"""Analytical controls for P103. Run from the repository root with Python."""
from fractions import Fraction as Q
from pathlib import Path
import subprocess
import sys

import sympy as sp

from overlap import Interval, joint_fit, projected_share, threshold, unmeasured_share

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "R200"))
from joint import pure_interval, uniform_boxes


def points(*ratios):
    return [(v, v) for v in ratios]


def verify_boxes(boxes, expected):
    measured = projected_share(boxes)
    assert measured == expected, (boxes, measured, expected)
    assert joint_fit(boxes) == (expected is not None)
    assert projected_share(boxes[:3]) == unmeasured_share(boxes[:3])


def check_projection():
    verify_boxes(points(2, 3, Q(9, 2), Q(1, 4)), Interval(Q(6, 7), Q(10, 11), False, False))
    verify_boxes(points(3, 2, Q(9, 2), Q(1, 4)), Interval(Q(6, 7), Q(10, 11), False, False))
    verify_boxes(points(2, 3, Q(9, 2), 1), None)
    verify_boxes(points(2, 3, 4, 1), None)
    verify_boxes(points(2, 3, 5, 1), None)
    verify_boxes(points(2, 2, 2, 2), Interval(0, 1, False, False))
    verify_boxes(points(2, 2, 3, Q(1, 2)), Interval(Q(2, 3), Q(2, 3), True, True))
    verify_boxes([(2, 2), (2, 2), (Q(5, 2), 3), (Q(1, 2), Q(1, 2))],
                 Interval(Q(1, 3), Q(2, 3), True, True))
    assert unmeasured_share(points(2, 3, Q(9, 2))) == Interval(Q(3, 4), 1, False, False)
    assert unmeasured_share(points(2, 3, 5)) is None
    assert unmeasured_share(points(2, 3, Q(6, 5))) is None
    # Positive C alone cannot repair a missing ratio on the calibration line.
    assert pure_interval(((1, 1), (2, 2), (4, 4)), 1, 1) is None
    print("PASS strict, reversed, excluded, tied, singleton and closed share projections")


def check_threshold():
    examples = [
        ((2, 3, Q(13, 4), 1), (1, True)),
        ((2, 3, Q(9, 2), 1), (Q(11, 10), False)),
        ((2, 3, 5, 1), (Q(6, 5), False)),
        ((2, 3, 1, 4), (Q(3, 2), False)),
        ((1, 1, 4, 4), (4, True)),
        ((1, 1, 1, 1), (1, True)),
        ((2, 3, 4, 1), (1, False)),
    ]
    for ratios, expected in examples:
        assert threshold(ratios) == expected
        assert threshold([1/Q(x) for x in ratios]) == expected
        assert threshold([7*Q(x) for x in ratios]) == expected
        # The two endpoints scale by q, hence multiplying all intervals by
        # q gives rational [x, K*x]. Homogeneity leaves the share unchanged.
        contact, included = expected
        for K in {Q(1), Q(contact), Q(contact)+Q(1, 100)}:
            intervals = [(v, v*K) for v in ratios]
            fits = K > contact or (K == contact and included)
            assert joint_fit(intervals) == fits
            assert (projected_share(intervals) is not None) == fits
            assert projected_share(intervals[:3]) == unmeasured_share(intervals[:3])
        # Replay against all three counts, with a nonunit positive line.
        q = sp.sqrt(sp.sympify(contact))
        columns = [(2, 2*x, 6+10*x) for x in ratios]
        for x, box in zip(ratios, uniform_boxes(columns, q)):
            lo, hi = pure_interval(box, sp.Integer(3), sp.Integer(5))
            assert sp.simplify(lo-x/q) == 0 and sp.simplify(hi-x*q) == 0
    print("PASS exact K thresholds, open/closed contact, reciprocal symmetry and P102 projection")


def check_off_line():
    # Nominal x3=x4=8. Separate mixture and ratio geometry fit at 9/4,
    # but a shared solution forces q^3>12 when q^2<8.
    q = Q(9, 4)
    columns = ((1, 1, 3), (1, 2, 1), (1, 8, 1), (1, 8, 1))
    for A, B, C in columns:
        prediction = Q(3, 2)*A+Q(1, 16)*B
        assert C/q <= prediction <= C*q
    boxes = [(B/q, B*q) for _, B, _ in columns]
    assert joint_fit(boxes) and projected_share(boxes) is not None
    assert q*q < 8 and 3/q > 2*q*q/8
    # At cubic contact y is forced flat. A line with zero slope is forbidden.
    root = sp.real_root(12, 3)
    assert root**2 < 8 and sp.simplify(3/root-root**2/4) == 0
    print("PASS separate-fit obstruction off the nominal calibration line")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run these checks with Python assertions enabled")
    for filename in ("actions.py", "review.py", "share-review.py"):
        subprocess.run([sys.executable, HERE / filename], check=True)
    check_projection()
    check_threshold()
    check_off_line()
