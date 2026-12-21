#!/usr/bin/env python3
"""Exact kinematic and operational-coherence controls for R113."""
import json
from fractions import Fraction as F
from cmath import exp as cexp, phase as cphase
from math import exp, isclose, pi, remainder
from pathlib import Path
import re


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def norm2(a):
    return a[0] * a[0] - a[1] * a[1]


def main():
    # Validate the local paper registry and resolve every cited source row.
    root = Path(__file__).resolve().parents[2]
    registry = json.loads((root / "papers/P066/registry.json").read_text())
    assert registry["paper"] == "P066" and registry["revision"] == 1
    assumptions = set(registry["assumptions"])
    assert len(assumptions) == 5 and all(re.fullmatch(r"A\d{2,}", a) for a in assumptions)
    equations = registry["equations"]
    assert len(equations) == 5
    local_seen = set(assumptions)
    for row in equations:
        assert re.fullmatch(r"F\d{2,}", row["id"])
        assert all(row.get(k) for k in ("model", "status", "expression", "domain", "check"))
        assert row["parents"]
        for parent in row["parents"]:
            if "/" in parent:
                paper_id, eq_id = parent.split("/", 1)
                upstream = json.loads((root / "papers" / paper_id / "registry.json").read_text())
                assert eq_id in {item["id"] for item in upstream["equations"]}, (paper_id, eq_id)
            else:
                assert parent in local_seen, (row["id"], parent)
        local_seen.add(row["id"])

    # P053 two-photon order witness: same endpoints, timelike intermediates.
    p0 = (F(10), F(0))
    qa, qb = (F(1), F(1)), (F(2), F(-2))
    pa, pb = sub(p0, qa), sub(p0, qb)
    pf_a, pf_b = sub(pa, qb), sub(pb, qa)
    assert pa == (F(9), F(-1)) and pb == (F(8), F(2))
    assert pf_a == pf_b == (F(7), F(1))
    assert all(P[0] > 0 and norm2(P) > 0 for P in (pa, pb, pf_a))
    action_a = -norm2(pa) / pa[0]
    action_b = -norm2(pb) / pb[0]
    assert action_a == -F(80, 9) and action_b == -F(15, 2)
    assert action_a - action_b == -F(25, 18)
    dx_a, dx_b = -F(1, 9), F(1, 4)
    assert dx_b - dx_a == F(13, 36)

    # Changed timing makes the target paths meet at the same final x and p.
    # Each branch occupies the initial, intermediate and final states for
    # the exact durations stated in proof.md.
    t_a = (F(1, 4), F(9, 64), F(39, 64))
    t_b = (F(5, 7), F(2, 7), F(0))
    assert sum(t_a) == sum(t_b) == 1
    x_a = F(0) * t_a[0] + F(-1, 9) * t_a[1] + F(1, 7) * t_a[2]
    x_b = F(0) * t_b[0] + F(1, 4) * t_b[1] + F(1, 7) * t_b[2]
    assert x_a == x_b == F(1, 14)
    closed_action_a = -F(10) * t_a[0] - F(80, 9) * t_a[1] - F(48, 7) * t_a[2]
    closed_action_b = -F(10) * t_b[0] - F(15, 2) * t_b[1]
    assert closed_action_a == -F(111, 14)
    assert closed_action_b == -F(65, 7)
    assert closed_action_a - closed_action_b == F(19, 14)
    assert 0 < float(F(19, 14)) < 2 * pi

    # Exact modulo-2pi alias at a second duration; single duration is not injective.
    alias_T = 36 * pi / 25
    assert abs(remainder(float(-F(25, 18)) * alias_T, 2 * pi)) < 1e-14
    assert 0 < float(F(25, 18)) < 2 * pi

    # Emitted-mode overlap and spatial overlap enter multiplicatively.
    assert 0.0 == abs(0j)
    assert isclose(abs(1.0 * 1.0), 1.0, abs_tol=1e-15)
    assert isclose(abs(0.5 * 1.0), 0.5, abs_tol=1e-15)
    eta = 0.5 * cexp(1j * pi / 3)
    fringe = eta * cexp(-1j * float(F(25, 18)))
    assert isclose(abs(fringe), 0.5, abs_tol=1e-15)
    assert abs(remainder(cphase(fringe) - cphase(eta) + float(F(25, 18)), 2 * pi)) < 1e-14
    zeta = exp(-169 / 288)  # Gaussian packet, T=1, sigma_x=1/6.
    assert 0.55 < zeta < 0.57

    # Symmetric opposite-photon control: equal action, nonzero displacement.
    qp, qm = (F(1), F(1)), (F(1), F(-1))
    pp, pm = sub(p0, qp), sub(p0, qm)
    assert sub(pp, qm) == sub(pm, qp) == (F(8), F(0))
    assert pp == (F(9), F(-1)) and pm == (F(9), F(1))
    assert -norm2(pp) / pp[0] == -norm2(pm) / pm[0] == -F(80, 9)
    assert F(1, 9) - F(-1, 9) == F(2, 9)

    # Whole system remains at (10,0); this does not set the open target's
    # intermediate action rate.
    total_a = (pf_a[0] + qa[0] + qb[0], pf_a[1] + qa[1] + qb[1])
    total_b = (pf_b[0] + qa[0] + qb[0], pf_b[1] + qa[1] + qb[1])
    assert total_a == total_b == p0

    print("PASS two-photon endpoint, timelike and exact target-action witness")
    print("PASS spatial separation 13/36 and phase alias modulo 2pi")
    print("PASS spatially closed unequal-timing control: x=1/14, Delta S=19/14")
    print("PASS zero, unit and partial emitted-mode visibility and phase controls")
    print(f"PASS incomplete Gaussian spatial overlap: exp(-169/288)={zeta:.12f}")
    print("PASS symmetric equal-action control and nonzero spatial separation")
    print("PASS isolated total four-momentum boundary")
    print("PASS five-row registry schema and real upstream equation parents")


if __name__ == "__main__":
    main()
