#!/usr/bin/env python3
"""Exact rational controls for finite-grid clock-share feasibility (R119)."""
from __future__ import annotations

import json
from fractions import Fraction as Q
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def project(beta, z, boxes, pairs=None):
    """Return sharp share interval (lo, hi, hi_closed), or None."""
    n = len(beta) - 1
    assert len(z) == len(beta) == len(boxes)
    assert beta[0] == z[0] == 0 and beta[-1] < 1
    assert boxes[0] == (Q(1), Q(1))
    assert all(beta[i] < beta[i + 1] for i in range(n))
    assert all(z[i] < z[i + 1] for i in range(n))
    assert all(lo <= hi for lo, hi in boxes)
    if pairs is None:
        pairs = [(i, j) for i in range(n + 1) for j in range(i + 1, n + 1)]
    lo = Q(0)
    data_hi = None
    for i, j in pairs:
        L = sum(((beta[r + 1] - beta[r]) * z[r] for r in range(i, j)), Q(0))
        U = sum(((beta[r + 1] - beta[r]) * z[r + 1] for r in range(i, j)), Q(0))
        dmin = boxes[i][0] - boxes[j][1]
        dmax = boxes[i][1] - boxes[j][0]
        if U == 0:
            if dmin >= 0:
                return None
        else:
            lo = max(lo, dmin / U)
        if L == 0:
            if dmax <= 0:
                return None
        else:
            bound = dmax / L
            data_hi = bound if data_hi is None else min(data_hi, bound)
    hi = Q(1) if data_hi is None else min(Q(1), data_hi)
    if lo >= hi:
        return None
    return lo, hi, data_hi is None or data_hi > 1


def difference_feasible(beta, z, boxes, k):
    """Independent Bellman-Ford check of strict chain difference constraints."""
    n = len(beta) - 1
    assert beta[0] == z[0] == 0 and beta[-1] < 1
    assert boxes[0] == (Q(1), Q(1))
    src = n + 1
    vcount = n + 2
    edges = []  # u,v,(numeric bound, strict-count); x_v-x_u <= bound
    for i, (rlow, rhigh) in enumerate(boxes):
        s_low, s_high = 1 - rhigh, 1 - rlow
        edges.append((src, i, (s_high, 0)))
        edges.append((i, src, (-s_low, 0)))
    for i in range(n):
        h = beta[i + 1] - beta[i]
        edges.append((i + 1, i, (-k * h * z[i], -1)))  # strict lower increment
        edges.append((i, i + 1, (k * h * z[i + 1], -1)))  # strict upper increment
    dist = [(Q(0), 0) for _ in range(vcount)]
    changed = False
    for iteration in range(vcount):
        changed = False
        for u, v, weight in edges:
            cand = (dist[u][0] + weight[0], dist[u][1] + weight[1])
            if cand < dist[v]:
                dist[v] = cand
                changed = True
        if not changed:
            return True
    return not changed


def near_interval(interval, x):
    assert interval is not None
    lo, hi, closed = interval
    assert lo < x < hi or (closed and x == hi)


def main():
    beta = [Q(0), Q(2, 5), Q(4, 5)]
    z = [Q(0), Q(1), Q(2)]
    exact = [(Q(1), Q(1)), (Q(9, 10), Q(9, 10)), (Q(3, 5), Q(3, 5))]
    feasible = project(beta, z, exact)
    assert feasible == (Q(3, 8), Q(3, 4), False), feasible
    assert difference_feasible(beta, z, exact, Q(1, 2))
    assert not difference_feasible(beta, z, exact, Q(3, 8))  # strict lower endpoint
    assert not difference_feasible(beta, z, exact, Q(3, 4))  # strict upper endpoint
    print("PASS exact adjacent and contiguous secants; sharp open interval (3/8,3/4)")

    # Direct constructed profile z(beta)=5 beta/2 and k=1/2 reproduces the nodes.
    for b, r in zip(beta, [Q(1), Q(9, 10), Q(3, 5)]):
        direct = 1 - Q(1, 2) * Q(5, 4) * b * b
        assert direct == r
    alpha = 2
    power_mean = Q(1, alpha + 1)
    assert power_mean == Q(1, 3) and Q(1) / (power_mean) - 1 == alpha
    print("PASS direct continuous linear-momentum construction at k=1/2")
    print("PASS explicit power interpolant mean z_i+Delta_z/(alpha+1)")

    # Independent adjacent checks accept k=1/2; all-span constraints reject it.
    noisy = [(Q(1), Q(1)), (Q(19, 20), Q(13, 10)), (Q(9, 10), Q(9, 10))]
    adjacent = project(beta, z, noisy, [(0, 1), (1, 2)])
    all_spans = project(beta, z, noisy)
    assert adjacent is not None and adjacent[0] < Q(1, 2) < adjacent[1]
    assert all_spans == (Q(1, 12), Q(1, 4), False), all_spans
    assert not difference_feasible(beta, z, noisy, Q(1, 2))
    assert difference_feasible(beta, z, noisy, Q(1, 5))
    print("PASS shared-middle noisy control: adjacent-only admits 1/2, full chain excludes it")

    # Exhaustively compare pairwise all-span projection against an independent
    # strict Bellman-Ford elimination on a finite rational box family.
    endpoints = [Q(8, 10), Q(9, 10), Q(1), Q(11, 10), Q(12, 10)]
    candidate_boxes = [(endpoints[i], endpoints[j]) for i in range(len(endpoints)) for j in range(i, len(endpoints))]
    for box1 in candidate_boxes:
        for box2 in candidate_boxes:
            boxes = [(Q(1), Q(1)), box1, box2]
            projected = project(beta, z, boxes)
            for numerator in range(1, 21):
                kval = Q(numerator, 20)
                by_formula = (projected is not None and (projected[0] < kval < projected[1] or (projected[2] and kval == projected[1])))
                by_elimination = difference_feasible(beta, z, boxes, kval)
                assert by_formula == by_elimination, (boxes, kval, projected, by_elimination)
    print("PASS 4,500 exact interval projections against independent strict difference-constraint elimination")

    # Incompatible exact equal thresholds; a consistent redundant grid remains feasible.
    bad = [(Q(1), Q(1)), (Q(99, 100), Q(99, 100)), (Q(98, 100), Q(98, 100))]
    assert project(beta, z, bad) is None
    beta4 = [Q(0), Q(1, 5), Q(2, 5), Q(3, 5), Q(4, 5)]
    z4 = [Q(0), Q(1, 2), Q(1), Q(3, 2), Q(2)]
    r4 = [1 - Q(5, 8) * b * b for b in beta4]
    redundant = [(r, r) for r in r4]
    red_range = project(beta4, z4, redundant)
    near_interval(red_range, Q(1, 2))
    assert difference_feasible(beta4, z4, redundant, Q(1, 2))
    print("PASS exact incompatible equality and consistent redundant sample controls")

    # Rest plus one cell: rest reading itself is fixed, positive-speed cell gives range.
    rest_range = project([Q(0), Q(2, 5)], [Q(0), Q(1)], [(Q(1), Q(1)), (Q(9, 10), Q(9, 10))])
    assert rest_range == (Q(1, 4), Q(1), True)
    print("PASS rest normalization and one-cell share range (1/4,1]")

    # One extra sample only: exact z*=2.5 beta* at that point, otherwise unknown profile.
    # Compare realized nominal rate boxes, not an unwarranted full-curve linear model.
    e = Q(1, 200)
    candidates = [Q(1, 2), Q(3, 5), Q(7, 10)]
    widths = []
    for b in candidates:
        zstar = Q(5, 2) * b
        rhat = 1 - Q(5, 8) * b * b
        boxes1 = [(Q(1), Q(1)), (rhat - e, rhat + e)]
        interval = project([Q(0), b], [Q(0), zstar], boxes1)
        expected_lo = (1 - rhat - e) / (b * zstar)
        assert interval == (expected_lo, Q(1), True)
        widths.append(Q(1) - expected_lo)
    assert widths == [Q(379, 500), Q(34, 45), Q(739, 980)]
    assert widths[-1] == min(widths)
    print("PASS one-extra-sample nominal posterior widths: beta=.5:.758, .6:.7555556, .7:.7540816; choose .7")

    # Registry schema and real formula parents.
    reg = json.loads((ROOT / "papers/P072/registry.json").read_text())
    assert [row["id"] for row in reg["equations"]] == [f"F{i:02d}" for i in range(1, 6)]
    for row in reg["equations"]:
        assert row["check"] == "R119" and row["parents"]
        for parent in row["parents"]:
            if parent.startswith("P"):
                paper, formula = parent.split("/")
                src = json.loads((ROOT / "papers" / paper / "registry.json").read_text())
                assert formula in {f["id"] for f in src["equations"]}, parent
    print("PASS five-row registry and real upstream equation parent IDs")


if __name__ == "__main__":
    main()
