"""Sharp rational overlap fractions from projected ratio boxes (R213).

Each generated comparison is A + B*r > 0 (or >= 0 for a weak row).
Eliminate the common B contribution analytically before clipping r.
"""
from fractions import Fraction as Q
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "R212"))
from overlap import Interval, positive_boxes


def caps(high):
    """Affine upper caps on common B, sorted by increasing upper ratio."""
    inverse_sum = Q(0)
    for k, x in enumerate(sorted(high), 1):
        inverse_sum += 1/x
        yield 1/inverse_sum, (k-1)/inverse_sum


def edge_slope(ratios, h, extreme):
    """Coefficient of r in F_X(r*h,extreme) = extreme + r*slope."""
    numerator = h + sum(max(x-h, 0) for x in ratios)
    denominator = 1 + sum(max(h/x-1, 0) for x in ratios)
    return numerator - extreme*denominator


def comparisons(boxes, union, intersection):
    n = len(boxes)
    if n < 2:
        raise ValueError("At least two constituent intervals are required")
    low, high = zip(*positive_boxes(boxes))
    (u, U), = positive_boxes([union])
    yield 0, 1, True
    yield 1, -1, True
    # The union has u > c, u > r*max(low), and u*sum(1/low) > W.
    yield U, -max(low), True
    inverse_sum = sum(1/x for x in low)
    yield U*inverse_sum-1, 1-n, True
    ceilings = list(caps(high))
    smallest, largest = min(low), max(high)
    if intersection is None:
        # c can tend to zero but cannot vanish.
        yield largest-u, sum(high)-largest, True
    else:
        (d, e), = positive_boxes([intersection])
        yield U, -d, True
        for intercept, slope in ceilings:
            yield intercept, slope-d, True
        ceilings.append((Q(0), e))
        yield largest-u, edge_slope(high, d, largest), min(high) != largest
        yield U-smallest, -edge_slope(low, e, smallest), max(low) != smallest
    partial = Q(0)
    for p, x in enumerate(sorted(low, reverse=True), 1):
        partial += x
        if p >= 2:
            for intercept, slope in ceilings:
                yield U+(p-1)*intercept, (p-1)*slope-partial, True


def share_interval(boxes, union, intersection=None):
    """Intersect the strict or weak half-lines. None denotes infeasibility."""
    low, high = Q(0), Q(1)
    left_closed = right_closed = False
    for intercept, slope, strict in comparisons(boxes, union, intersection):
        if not slope:
            if intercept < 0 or (strict and intercept == 0):
                return None
            continue
        endpoint = -Q(intercept)/slope
        if slope > 0:
            if endpoint > low:
                low, left_closed = endpoint, not strict
            elif endpoint == low and strict:
                left_closed = False
        else:
            if endpoint < high:
                high, right_closed = endpoint, not strict
            elif endpoint == high and strict:
                right_closed = False
    result = Interval(low, high, left_closed, right_closed)
    return result if result.contains((low+high)/2) else None
