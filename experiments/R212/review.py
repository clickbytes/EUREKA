"""Independent exact controls for R212 review claims (Fraction only)."""
from fractions import Fraction as Q


def f03_ok(intervals):
    """The proposed fixed-calibration interval criterion.

    intervals are (L,H) for x1,x2,x3,x4 after projection to one fixed
    positive calibration.  This checks nonempty projections, then either
    the common-point branch or the two strict endpoint tests.
    """
    (l1, h1), (l2, h2), (l3, h3), (l4, h4) = intervals
    if any(lo <= 0 or lo > hi for lo, hi in intervals):
        return False
    if max(l1, l2, l3, l4) <= min(h1, h2, h3, h4):
        return True
    upper = max(h1, h2, h1 + h2 - l4)
    reciprocal_upper = max(1 / l1, 1 / l2, 1 / l1 + 1 / l2 - 1 / h4)
    return l3 < upper and 1 / h3 < reciprocal_upper


def nominal_threshold(a, b, u, h):
    """Correct nominal-family strict infimum candidate, in K=q^2."""
    direct = min(u / max(a, b), (u + h) / (a + b))
    reciprocal = min(min(a, b) / u,
                     (1 / u + 1 / h) / (1 / a + 1 / b))
    return max(direct, reciprocal)


def mistaken_draft_denominator(a, b, u, h):
    """Rejected minus-sign version from my first draft; not scope text."""
    return (1 / u + 1 / h) / (1 / a + 1 / b - 1 / h)


def main():
    # F03: strict interior realization.  A1=A2=5/4, A4=1 and
    # (x1,x2,x4)=(2,3,1) yield x3=(5/2+15/4-1)/(3/2)=7/2.
    boxes = ((Q(2), Q(2)), (Q(3), Q(3)),
             (Q(7, 2), Q(7, 2)), (Q(1), Q(1)))
    assert f03_ok(boxes)
    A1 = A2 = Q(5, 4)
    x3 = (2 * A1 + 3 * A2 - 1) / (A1 + A2 - 1)
    assert x3 == Q(7, 2)
    assert A1 > 1 and A2 > 1
    # Both action channels have positive exclusive pieces: B1=2A1,
    # B2=3A2 and B4=1, so B1>B4 and B2>B4.

    # F03: endpoint-only contact with distinct pure points is forbidden.
    # Its maximum union ratio is the unattained A1=A2=A4=1 limit, 2+3-1=4.
    assert not f03_ok(((Q(2), Q(2)), (Q(3), Q(3)),
                       (Q(4), Q(4)), (Q(1), Q(1))))
    # F03: full tie is allowed and has a positive-action realization.
    assert f03_ok(tuple((Q(2), Q(2)) for _ in range(4)))
    A1, A2, A4 = Q(2), Q(3), Q(1)
    B1, B2, B4 = 2 * A1, 2 * A2, 2 * A4
    assert A1 > A4 and A2 > A4 and B1 > B4 and B2 > B4
    assert (B1 + B2 - B4) / (A1 + A2 - A4) == 2

    # F04 nominal examples from the visible design controls.  The first is
    # already in the strict attainable hull; the latter two require widening.
    assert nominal_threshold(Q(2), Q(3), Q(13, 4), Q(1)) == Q(17, 20)
    assert nominal_threshold(Q(2), Q(3), Q(9, 2), Q(1)) == Q(11, 10)
    assert nominal_threshold(Q(2), Q(3), Q(5), Q(1)) == Q(6, 5)
    # Reciprocal-side exact control: the scope's correct contact is K=3/2;
    # the reviewer's initial wrong-sign draft would give 15/7.
    rec = (Q(2), Q(3), Q(1), Q(4))
    assert nominal_threshold(*rec) == Q(3, 2)
    assert mistaken_draft_denominator(*rec) == Q(15, 7)
    # The formula is invariant under reciprocal reparameterization and
    # under exchanging the two exclusive pieces.
    inv = tuple(1 / x for x in rec)
    assert nominal_threshold(*inv) == nominal_threshold(*rec)
    assert nominal_threshold(rec[1], rec[0], rec[2], rec[3]) == nominal_threshold(*rec)
    # At K=11/10, the strict nominal-family contact is excluded by the
    # candidate's strict branch.  A common tie is separately weakly allowed
    # at its spread threshold K=max/min.
    assert not (Q(11, 10) > nominal_threshold(Q(2), Q(3), Q(9, 2), Q(1)))
    tie_spread = max(Q(2), Q(3), Q(9, 2), Q(1)) / min(
        Q(2), Q(3), Q(9, 2), Q(1))
    assert tie_spread == Q(9, 2)
    assert tie_spread >= nominal_threshold(Q(2), Q(3), Q(9, 2), Q(1))
    assert Q(11, 10) == nominal_threshold(Q(2), Q(3), Q(9, 2), Q(1))
    assert tie_spread > Q(11, 10)  # strict branch contact is excluded here
    print("PASS F03 strict construction, excluded endpoint, and common tie")
    print("PASS F04 exact nominal thresholds 17/20, 11/10, 6/5")
    print("PASS F04 reciprocal threshold 3/2; first-draft sign error caught")


if __name__ == "__main__":
    main()
