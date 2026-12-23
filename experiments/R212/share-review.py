from fractions import Fraction as F
import sys
sys.path.insert(0, "experiments/R212")
from overlap import projected_share


def bounds(a, b, r):
    """Strict feasible interval for u, with a <= b and 0 < r < 1."""
    return max(r * b, (1 + r) * a * b / (a + b)), b + r * a


def projected_range(L1, H1, L2, H2, L3, H3):
    lo = max(F(0), (L3 - max(H1, H2)) / min(H1, H2))
    hi = min(F(1), H3 / L1) + min(F(1), H3 / L2) - 1
    return lo, hi


def construct(a, b, r, u):
    """Find rational s,h witnessing strict feasibility; raise if obstructed."""
    lower, upper = bounds(a, b, r)
    assert lower < u < upper
    # Search rational s strictly between r and 1. For any such s with
    # max(as,b(1+r-s)) < u, choose positive h below both exclusive B terms.
    for n in range(2, 1000):
        for k in range(1, n):
            s = r + (1 - r) * F(k, n)
            cap = min(a * s, b * (1 + r - s))
            total = a * s + b * (1 + r - s)
            if cap < u < total:
                h = (total - u) / r
                if 0 < r * h < cap:
                    return s, h
    raise AssertionError("rational witness not found")


def test_fixed():
    a, b, r = F(1), F(2), F(1, 2)
    lo, hi = bounds(a, b, r)
    assert (lo, hi) == (F(1), F(5, 2))
    # Interior witness and exact reconstructed action sums.
    u = F(3, 2)
    s, h = construct(a, b, r, u)
    A1, A2, A3, A4 = s, 1 + r - s, F(1), r
    B1, B2, B3, B4 = a * A1, b * A2, u, r * h
    assert A1 > A4 and A2 > A4
    assert B1 > B4 and B2 > B4
    assert A1 + A2 == A3 + A4
    assert B1 + B2 == B3 + B4


def compare_projected(box):
    L1, H1, L2, H2, L3, H3 = box
    lo, hi = projected_range(*box)
    oracle = projected_share(((L1, H1), (L2, H2), (L3, H3)))
    if lo < hi:
        assert oracle is not None, (box, lo, hi, oracle)
        assert (oracle.low, oracle.high, oracle.low_closed, oracle.high_closed) == (
            lo, hi, False, False), (box, lo, hi, oracle)
    else:
        assert oracle is None, (box, lo, hi, oracle)


def test_projected():
    examples = [
        (F(1), F(2), F(2), F(3), F(2), F(4)),
        (F(2), F(4), F(1), F(3), F(3), F(5)),
        (F(1), F(1), F(1), F(1), F(3), F(3)),  # empty: strict bounds meet
        (F(1), F(3), F(2), F(4), F(1), F(2)),
    ]
    for box in examples:
        compare_projected(box)
    lo, hi = projected_range(*examples[0])
    assert (lo, hi) == (F(0), F(1))
    # Strict endpoint control for a nontrivial projected range.
    box = (F(2), F(3), F(4), F(5), F(3), F(7, 2))
    lo, hi = projected_range(*box)
    assert (lo, hi) == (F(0), F(7, 8))
    assert lo < F(4, 5) < hi
    compare_projected(box)


if __name__ == "__main__":
    test_fixed()
    test_projected()
    print("PASS R212 unmeasured-intersection exact controls")
