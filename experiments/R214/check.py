"""R214 exact analytical checks. Optional Z3 audit is separate."""
from fractions import Fraction as Q
from pathlib import Path
import subprocess
import sys

from masks import bounds, contact, projected_fit, recover
from incidence import common_admissible, pair_admissible
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "R200"))
from joint import pure_interval


def check_columns(cols, alpha, beta, k):
    pieces, gains = recover(cols, alpha, beta, k)
    assert min(min(a, b) for a, b in pieces) > 0 and min(gains) > 0
    rows = [(0, 3), (1, 3), (2, 3)] if k == 3 else [(0, 3, 4), (1, 3, 5), (2, 4, 5)]
    for col, gain, row in zip(cols, gains, [*rows, range(len(pieces))], strict=True):
        a, b = [gain * sum(pieces[j][c] for j in row) for c in (0, 1)]
        assert col == (a, b, alpha*a + beta*b)


def main():
    for s, pair, common in [([Q(4, 5)]*3, False, True),
                            ([Q(1, 10), Q(4, 5), Q(4, 5)], True, False),
                            ([Q(2, 3)]*3, False, True)]:
        assert (pair_admissible(s), common_admissible(s)) == (pair, common)
    x = (1, 1, 1)
    for k in (2, 3):
        assert bounds(x, k) == (Q(1, k), k)
        for u in (Q(1), Q(2), Q(5, 2), Q(1, 2), Q(2, 5)):
            cols = [(1, 1, 2)]*3 + [(1, u, 1+u)]
            if k == 3 or u == 1:
                check_columns(cols, 1, 1, k)
            else:
                assert recover(cols, 1, 1, k) is None
        assert bounds([1, 2, 4], k) == ((Q(2, 3), 6) if k == 2 else (Q(4, 7), 7))
        for u in (Q(1), Q(3, 4), Q(11, 2), Q(59999, 10000)):
            cols = [(a, a*b, 2*a+3*a*b) for a, b in zip([2, 3, 5, 7], [1, 2, 4, u])]
            check_columns(cols, 2, 3, k)
    print("PASS incomparable share domains, strict contacts, scaled columns and inversions")
    assert contact(x, Q(5, 2), 2) == contact(x, Q(2, 5), 2) == Q(5, 4)
    assert contact(x, 2, 2) == 1 and contact(x, Q(5, 2), 3) < 1
    assert not projected_fit([(1, 2)]*3, (4, 5), 2)
    assert projected_fit([(1, 2)]*3, (4, 5), 3)
    assert not projected_fit([(1, 2)]*3, (Q(1, 4), Q(1, 2)), 2)
    cols = [(Q(5, 6), Q(6, 5), Q(61, 30))]*3 + [(Q(6, 5), Q(25, 12), Q(197, 60))]
    check_columns(cols, 1, 1, 2)
    assert recover([(1, 1, 3)] + cols[1:], 1, 1, 2) is None
    assert pure_interval([(1, 1), (1, 1), (3, 3)], 1, 1) is None
    for t, answer in [(Q(21, 20), False), (Q(6, 5), True)]:
        projected = [pure_interval([(v/t, v*t) for v in obs], 1, 1)
                     for obs in [(1, 1, 2)]*3 + [(1, Q(5, 2), Q(7, 2))]]
        assert projected_fit(projected[:3], projected[3], 2) == answer
    print("PASS count boxes, calibration failure, threshold and exact six-piece recovery")
    for args in [([1, 2], 2), ([0, 1, 1], 3), ([1, 1, 1], 1)]:
        try:
            bounds(*args)
        except ValueError:
            continue
        raise AssertionError(args)
    for name in ("incidence", "witness", "geometry", "tolerance", "replay"):
        subprocess.run([sys.executable, HERE / (name+".py")], check=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
