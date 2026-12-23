"""Exact reviewer controls for R212/F01, F02, and F05 action relations.

Run from the repository root with ``.venv/bin/python experiments/R212/actions.py``.
Only rational arithmetic is used; these are algebraic checks under the
stipulated P102 clock response, not measurements or claims about nature.
"""

from fractions import Fraction as Q


def actions(e1, e2, shared):
    """Return (window 1, window 2, union, intersection) action pairs."""
    (l1, v1), (l2, v2), (lh, vh) = e1, e2, shared
    return ((l1 + lh, v1 + vh),
            (l2 + lh, v2 + vh),
            (l1 + l2 + lh, v1 + v2 + vh),
            (lh, vh))


def union_ratio(a, b, h, A1, A2):
    """Union B/A from constituent A weights and intersection ratio h."""
    A4 = Q(1)
    B4 = h
    B1, B2 = a * A1, b * A2
    return (B1 + B2 - B4) / (A1 + A2 - A4)


def known_equal_gain_affine(rows):
    """Check both pure count inclusion-exclusion identities rowwise."""
    # rows are four tuples in A, B, C column order, ordered 1,2,3,4.
    for column in range(3):
        if rows[2][column] != rows[0][column] + rows[1][column] - rows[3][column]:
            return False
    return True


def main():
    # Exact disjoint partition witness, all exclusive action components > 0.
    e1, e2, shared = (Q(1), Q(1)), (Q(1), Q(2)), (Q(1), Q(1))
    w1, w2, w3, w4 = actions(e1, e2, shared)
    assert w1 == (Q(2), Q(2))
    assert w2 == (Q(2), Q(3))
    assert w3 == (Q(3), Q(4))
    assert w4 == (Q(1), Q(1))
    assert w3[0] == w1[0] + w2[0] - w4[0]
    assert w3[1] == w1[1] + w2[1] - w4[1]
    assert w1[0] > w4[0] and w2[0] > w4[0]
    assert w1[1] > w4[1] and w2[1] > w4[1]

    # F02 parameterization: all t1,t2>0 are positive convex weights on
    # (a,b,c); explicitly check a nontrivial rational member and identity.
    a, b, h = Q(2), Q(3), Q(1)
    m1, m2 = max(Q(1), h / a), max(Q(1), h / b)
    c = (m1 * a + m2 * b - h) / (m1 + m2 - 1)
    t1, t2 = Q(2), Q(5)
    A1, A2 = m1 + t1, m2 + t2
    u = union_ratio(a, b, h, A1, A2)
    assert u == (t1 * a + t2 * b + (m1 + m2 - 1) * c) / (t1 + t2 + m1 + m2 - 1)
    assert min(a, b, c) < u < max(a, b, c)

    # Exact exterior branches of the inverse intersection test.
    h_high, u_high, t_high = Q(1, 4), Q(9, 2), Q(1, 16)
    assert union_ratio(a, b, h_high, Q(1) + t_high, Q(1) + t_high) == u_high
    assert h_high < a + b - u_high
    h_low, u_low, t_low = Q(10), Q(3, 2), Q(1, 2)
    m1_low, m2_low = max(Q(1), h_low / a), max(Q(1), h_low / b)
    assert union_ratio(a, b, h_low, m1_low + t_low, m2_low + t_low) == u_low
    assert 1 / h_low < 1 / a + 1 / b - 1 / u_low
    assert Q(6, 5) < Q(2) < Q(5)  # positive unmeasured-h interval

    # Normalize corrected A3=1. Unmeasured h: choose w_i=A_i/A3 in the
    # strict caps, then recover positive r=A4/A3 and h from inclusion-exclusion.
    u_overlap = Q(9, 2)
    w1, w2 = Q(9, 10), Q(39, 40)
    r_unmeasured = w1 + w2 - 1
    h_recovered = (a * w1 + b * w2 - u_overlap) / r_unmeasured
    assert r_unmeasured == Q(7, 8)
    assert max(Q(0), (u_overlap - b) / a) < r_unmeasured
    assert r_unmeasured < min(Q(1), u_overlap / a) + min(Q(1), u_overlap / b) - 1
    assert Q(0) < w1 < min(Q(1), u_overlap / a)
    assert Q(0) < w2 < min(Q(1), u_overlap / b)
    assert r_unmeasured < w1 and r_unmeasured < w2
    assert w1 + w2 > 1 and a * w1 + b * w2 > u_overlap
    assert h_recovered == Q(9, 35)
    assert a * w1 > h_recovered * r_unmeasured
    assert b * w2 > h_recovered * r_unmeasured

    # Measured h=1/4 gives D=1, v=19/4. Strict w in (2,3) implies
    # 6/7 < lambda=r < 10/11; t1=t2=1/16 is an exact interior witness.
    h_measured, v = Q(1, 4), Q(19, 4)
    r_measured, w = Q(8, 9), Q(5, 2)
    assert u_overlap == r_measured * v + (1 - r_measured) * w
    assert Q(6, 7) < r_measured < Q(10, 11)
    assert (u_overlap - b) / (v - b) == Q(6, 7)  # w=b contact
    assert (u_overlap - a) / (v - a) == Q(10, 11)  # w=a contact
    assert union_ratio(a, b, h_measured, Q(17, 16), Q(17, 16)) == u_overlap

    # Componentwise strictness is essential: t_i=0 is an excluded boundary.
    assert not (A1 == m1) and not (A2 == m2)
    assert (A1 > 1 and a * A1 > h and A2 > 1 and b * A2 > h)

    # Same true action history, but independent positive post-integration gains
    # (1,1,2,1). It satisfies free-gain F01 and violates known-equal-gain F05.
    latent = ((Q(2), Q(2)), (Q(2), Q(3)), (Q(3), Q(4)), (Q(1), Q(1)))
    gains = (Q(1), Q(1), Q(2), Q(1))
    counts = tuple((g * L, g * V, g * (L + V))
                   for (L, V), g in zip(latent, gains))
    assert counts == ((Q(2), Q(2), Q(4)),
                      (Q(2), Q(3), Q(5)),
                      (Q(6), Q(8), Q(14)),
                      (Q(1), Q(1), Q(2)))
    assert all(C == A + B for A, B, C in counts)  # alpha=beta=1
    assert all(counts[2][j] == 2 * counts[0][j] + 2 * counts[1][j] - 2 * counts[3][j]
               for j in range(3))
    assert not known_equal_gain_affine(counts)

    print("PASS overlap action inclusion-exclusion and positivity")
    print("PASS strict ratio hull construction: a=2, b=3, h=1, u=23/8")
    print("PASS both exact inverse-h exterior branches and unmeasured-h interval")
    print("PASS normalized-A3 unmeasured r interval and positive reconstruction")
    print("PASS measured-intersection r interval, endpoint exclusion, and witness")
    print("PASS free positive gains fit; equal-gain affine control rejects")


if __name__ == "__main__":
    main()
