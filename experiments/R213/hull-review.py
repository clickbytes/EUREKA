"""Exact rational controls for the R213 common-intersection hull."""
from fractions import Fraction as Q


def vertex(xs, h):
    n = len(xs)
    ms = [max(Q(1), h / x) for x in xs]
    D = sum(ms) - (n - 1)
    v = (sum(m * x for m, x in zip(ms, xs)) - (n - 1) * h) / D
    return v, ms, D


def union_ratio(xs, h, ts):
    n = len(xs)
    v, ms, D = vertex(xs, h)
    return (D * v + sum(t * x for t, x in zip(ts, xs))) / (D + sum(ts))


def main():
    v2, m2, D2 = vertex([Q(2), Q(3)], Q(1))
    assert (m2, D2, v2) == ([Q(1), Q(1)], Q(1), Q(4))
    vt, mt, Dt = vertex([Q(2), Q(2), Q(2)], Q(2))
    assert (mt, Dt, vt) == ([Q(1)] * 3, Q(1), Q(2))

    xs = [Q(1), Q(4), Q(4)]
    h = Q(2)
    v, ms, D = vertex(xs, h)
    assert (ms, D, v) == ([Q(2), Q(1), Q(1)], Q(2), Q(3))
    assert min(xs + [v]) < Q(7, 2) < max(xs + [v])
    assert union_ratio(xs, h, [Q(1, 2)] * 3) == Q(3)

    # Mixed low/high ratios invalidate the naive sum vertex: one low x<h.
    mixed = [Q(17, 5), Q(4), Q(4)]
    hm = Q(7, 2)
    vm, mm, Dm = vertex(mixed, hm)
    assert mm == [Q(35, 34), Q(1), Q(1)]
    assert Dm == Q(35, 34)
    assert vm == Q(153, 35)  # 4.371..., above both high constituents
    target = Q(21, 5)
    naive = sum(mixed) - 2*hm
    assert target < vm < naive == Q(22, 5)
    assert naive-vm == sum((m-1)*(vm-x) for m, x in zip(mm, mixed))
    assert max(xs + [v]) < Q(9, 2) < sum(xs)-2*h == 5
    assert Q(2, 9) < max(1/x for x in xs)
    assert max(mixed) < target < vm
    t = Q(179, 425)
    ts = [Q(1, 100), t, t]
    assert union_ratio(mixed, hm, ts) == target

    # Reciprocal channel exchange maps every exact ratio to its reciprocal.
    rec = [1 / x for x in mixed]
    vrec, _, _ = vertex(rec, 1 / hm)
    assert vrec == 1 / vm

    # Vertex is strictly increasing in each x_i on each max() branch.
    base = [Q(1), Q(4), Q(4)]
    vb = vertex(base, Q(2))[0]
    raised = [Q(5, 4), Q(4), Q(4)]
    vr = vertex(raised, Q(2))[0]
    assert vr > vb
    print("PASS n=2 reduction, n=3 hull, and full-tie singleton")
    print("PASS mixed-order vertex defeats naive unweighted sum")
    print("PASS reciprocal channel exchange")
    print("PASS vertex monotonicity control")


if __name__ == "__main__":
    main()
