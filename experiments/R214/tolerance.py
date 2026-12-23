"""Exact rational R214/F04 projected-box and calibration controls."""
from fractions import Fraction as Q


def inside_box(value, nominal, q):
    return nominal / q <= value <= nominal * q


def calibrated(column):
    a, b, c = column
    return a > 0 and b > 0 and c > 0 and c == a + b


def main():
    # q=e^epsilon=6/5, K=q^4=1296/625 > 5/4 and < 5.
    q = Q(6, 5)
    nominal_window = (Q(1), Q(1), Q(2))
    nominal_union = (Q(1), Q(5, 2), Q(7, 2))
    window = (Q(5, 6), Q(6, 5), Q(61, 30))
    union = (Q(6, 5), Q(25, 12), Q(197, 60))
    assert all(calibrated(c) for c in (window, union))
    assert all(inside_box(z, n, q) for z, n in zip(window, nominal_window))
    assert all(inside_box(z, n, q) for z, n in zip(union, nominal_union))

    r, u = window[1] / window[0], union[1] / union[0]
    assert r == Q(36, 25) and u == Q(125, 72)
    # Equal-ratio pair interval, checking both strict endpoints.
    lower = Q(1, 1) / (2 / r)
    upper = 2 * r
    assert lower == Q(18, 25) and upper == Q(72, 25)
    assert lower < u < upper

    # The upper contact is K=5/4; strictness means equality is excluded.
    assert Q(5, 2) * Q(4, 5) == 2  # (5/2)/K = 2 at K=5/4
    assert not (Q(2) < Q(2))
    # Lower endpoint at the upper-r, lower-u choice is r/2 < u iff K < 5.
    assert q**4 < 5

    # Same coordinatewise box, but off the calibration plane.
    off_plane = (Q(5, 6), Q(6, 5), Q(2))
    assert all(inside_box(z, n, q) for z, n in zip(off_plane, nominal_window))
    assert not calibrated(off_plane)

    # For the u=2 special case, every q>1 makes the upper endpoint strict;
    # at q=1 it remains an excluded equality.
    assert Q(2) * q**-2 < 2 * q**2
    assert not (Q(2) < Q(2))
    print("PASS R214 F04 rational calibrated columns above K=5/4")
    print("PASS R214 F04 both strict pair endpoints and calibration-loss control")
    print("PASS R214 F04 zero-threshold u=2 contact remains unattained")


if __name__ == "__main__":
    main()
