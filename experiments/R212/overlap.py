"""Exact R212 tests on positive ratio intervals, ordered W1, W2, union, intersection.

Use rational endpoints. The calibration is fixed before projecting the counts.
The nominal threshold is sharp only if one positive calibration fits all
nominal columns. For arbitrary columns it supplies a necessary ratio test.
"""
from fractions import Fraction as Q
from typing import NamedTuple


class Interval(NamedTuple):
    low: Q
    high: Q
    low_closed: bool
    high_closed: bool

    def contains(self, point):
        return ((point > self.low or (self.low_closed and point == self.low))
                and (point < self.high or (self.high_closed and point == self.high)))


def positive_boxes(boxes):
    result = tuple((Q(lo), Q(hi)) for lo, hi in boxes)
    if any(not 0 < lo <= hi for lo, hi in result):
        raise ValueError("Expected finite positive ordered endpoints")
    return result


def joint_fit(boxes):
    """Decide the full tie and both strict branches together."""
    (a, A), (b, B), (u, U), (h, H) = positive_boxes(boxes)
    if max(a, b, u, h) <= min(A, B, U, H):
        return True
    upper = max(A, B, A+B-h)
    inverse_upper = max(1/a, 1/b, 1/a+1/b-1/H)
    return u < upper and 1/U < inverse_upper


def threshold(ratios):
    """Return (infimum of K=exp(4 epsilon), is contact allowed?)."""
    a, b, u, h = map(Q, ratios)
    if min(a, b, u, h) <= 0:
        raise ValueError("Ratios must be positive")
    direct = min(u/max(a, b), (u+h)/(a+b))
    reciprocal = min(min(a, b)/u, (1/u+1/h)/(1/a+1/b))
    strict = max(direct, reciprocal)
    tie = max(a, b, u, h)/min(a, b, u, h)
    return max(Q(1), strict), strict < 1 or tie <= strict


def unmeasured_share(boxes):
    """Sharp corrected A4/A3 interval with an unmeasured common part."""
    (a, A), (b, B), (u, U) = positive_boxes(boxes)
    low = max(Q(0), (u-max(A, B))/min(A, B))
    high = min(Q(1), U/a) + min(Q(1), U/b) - 1
    return Interval(low, high, False, False) if low < high else None


# A row represents c.x <= b (strict rows use <). Normalizing the first
# nonzero coefficient removes duplicate positive rescalings without flipping
# an inequality. At equal bounds a strict version dominates a weak one.
def reduce_rows(rows):
    tight = {}
    for coeff, bound, strict in rows:
        pivot = next((abs(v) for v in coeff if v), None)
        if pivot is None:
            if bound < 0 or (strict and bound == 0):
                return None
            continue
        key = tuple(v/pivot for v in coeff)
        limit = bound/pivot
        if key not in tight or limit < tight[key][0] or (limit == tight[key][0] and strict):
            tight[key] = (limit, strict)
    return [(key, bound, strict) for key, (bound, strict) in tight.items()]


def eliminate(rows):
    """Eliminate the leading variable by pairing its lower and upper bounds."""
    lower = [row for row in rows if row[0][0] < 0]
    upper = [row for row in rows if row[0][0] > 0]
    for coeff, bound, strict in rows:
        if coeff[0] == 0:
            yield coeff[1:], bound, strict
    # reduce_rows normalized the leading coefficients to -1 and +1.
    for left, lo, lo_open in lower:
        for right, hi, hi_open in upper:
            yield tuple(a+b for a, b in zip(left[1:], right[1:])), lo+hi, lo_open or hi_open


def projected_share(boxes):
    """Project the linear action constraints, keeping exact endpoint flags.

    Variables in elimination order are z1, z2, c, w1, r. The corrected B
    readings and the corrected A readings are all divided by corrected A3.
    Supplying only three boxes drops the measured intersection constraint.
    """
    bounds = positive_boxes(boxes)
    if len(bounds) not in (3, 4):
        raise ValueError("Expected two windows, union and optional intersection")
    (a, A), (b, B), (u, U) = bounds[:3]
    rows = [
        ((0, 0, 0, 0, -1), 0, True),       # r > 0
        ((0, 0, 0, -1, 1), 0, True),       # w1 > r
        ((0, 0, 0, 1, 0), 1, True),        # w2 = 1+r-w1 > r
        ((0, 0, -1, 0, 0), 0, True),       # c > 0
        ((-1, 0, 1, 0, 0), 0, True),       # z1 > c
        ((0, -1, 1, 0, 0), 0, True),       # z2 > c
        ((-1, 0, 0, a, 0), 0, False),
        ((1, 0, 0, -A, 0), 0, False),
        ((0, -1, 0, -b, b), -b, False),
        ((0, 1, 0, B, -B), B, False),
        ((-1, -1, 1, 0, 0), -u, False),    # u <= z1+z2-c <= U
        ((1, 1, -1, 0, 0), U, False),
    ]
    if len(bounds) == 4:
        h, H = bounds[3]
        rows.extend([((0, 0, -1, 0, h), 0, False), ((0, 0, 1, 0, -H), 0, False)])
    rows = reduce_rows((tuple(map(Q, coeff)), Q(bound), strict) for coeff, bound, strict in rows)
    for _ in range(4):
        rows = reduce_rows(eliminate(rows))
        if rows is None:
            return None
    # 0 < r < 1 follows from the first three inequalities.
    endpoints = {coeff[0]: (bound, strict) for coeff, bound, strict in rows}
    low, low_open = endpoints[-1]
    high, high_open = endpoints[1]
    result = Interval(-low, high, not low_open, not high_open)
    return result if result.contains((high-low)/2) else None
