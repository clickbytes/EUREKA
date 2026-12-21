#!/usr/bin/env python3
"""Exact subset-DP and independent permutation controls for R111."""
from __future__ import annotations

import json
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
from typing import Iterable

import mpmath as mp


ROOT = Path(__file__).resolve().parents[2]
mp.mp.dps = 50
Vector = tuple[F, F]
Photon = tuple[F, F, str]  # energy, signed momentum, stable label


def mpf(x: F) -> mp.mpf:
    return mp.mpf(x.numerator) / x.denominator


def sub(p: Vector, q: Photon) -> Vector:
    return p[0] - q[0], p[1] - q[1]


def state(p0: Vector, photons: tuple[Photon, ...], mask: int) -> Vector:
    e, p = p0
    for i, q in enumerate(photons):
        if mask & (1 << i):
            e -= q[0]
            p -= q[1]
    return e, p


def phase_rate(p: Vector) -> F:
    e, x = p
    return (e * e - x * x) / e


def proper_rate(p: Vector) -> mp.mpf:
    e, x = p
    return mp.sqrt(mpf(e * e - x * x)) / mpf(e)


def validate(p0: Vector, photons: tuple[Photon, ...], slots: tuple[F, ...]) -> None:
    if not photons or len(slots) != len(photons):
        raise ValueError("a nonempty photon list needs one pre-event slot per event")
    if p0[0] <= 0 or p0[0] * p0[0] <= p0[1] * p0[1]:
        raise ValueError("initial target must be future timelike")
    if any(w < 0 for w in slots):
        raise ValueError("waiting slots must be nonnegative")
    for e, p, _ in photons:
        if e <= 0 or p * p != e * e:
            raise ValueError("each photon must be positive-energy and null")
    pf = state(p0, photons, (1 << len(photons)) - 1)
    if pf[0] <= 0 or pf[0] * pf[0] <= pf[1] * pf[1]:
        raise ValueError("final target must be strictly future timelike")
    # This is also a direct finite control of the future-cone lemma used in
    # proof: every subset is P_f plus a subset of the remaining future photons.
    for mask in range(1 << len(photons)):
        p = state(p0, photons, mask)
        if p[0] <= 0 or p[0] * p[0] <= p[1] * p[1]:
            raise AssertionError("future-timelike final state did not protect a prefix")


def dp_extrema(
    p0: Vector,
    photons: tuple[Photon, ...],
    slots: tuple[F, ...],
    objective: str,
    predecessors: tuple[int, ...] | None = None,
) -> tuple[tuple[object, tuple[int, ...]], tuple[object, tuple[int, ...]]]:
    """Return min/max values and orders using subset recurrence.

    The value at mask includes the slot before the next event. The full mask
    is the final post-event state and has zero continuation cost.
    """
    validate(p0, photons, slots)
    n = len(photons)
    all_mask = (1 << n) - 1
    pred = predecessors or tuple(0 for _ in photons)
    if len(pred) != n:
        raise ValueError("one predecessor mask is required per photon")
    if any(pred[i] & (1 << i) for i in range(n)):
        raise ValueError("event cannot precede itself")

    def rate(p: Vector):
        return phase_rate(p) if objective == "phase" else proper_rate(p)

    memo_min: dict[int, tuple[object, tuple[int, ...]]] = {all_mask: (F(0), ())}
    memo_max: dict[int, tuple[object, tuple[int, ...]]] = {all_mask: (F(0), ())}

    for size in range(n - 1, -1, -1):
        for mask in range(1 << n):
            if mask.bit_count() != size:
                continue
            choices = [i for i in range(n) if not mask & (1 << i) and pred[i] & ~mask == 0]
            if not choices:
                continue
            here = slots[size] * rate(state(p0, photons, mask))
            lows = [(here + memo_min[mask | (1 << i)][0], (i,) + memo_min[mask | (1 << i)][1]) for i in choices if mask | (1 << i) in memo_min]
            highs = [(here + memo_max[mask | (1 << i)][0], (i,) + memo_max[mask | (1 << i)][1]) for i in choices if mask | (1 << i) in memo_max]
            if lows:
                memo_min[mask] = min(lows, key=lambda x: x[0])
                memo_max[mask] = max(highs, key=lambda x: x[0])
    if 0 not in memo_min:
        raise ValueError("precedence constraints have no linear extension")
    return memo_min[0], memo_max[0]


def brute_extrema(
    p0: Vector,
    photons: tuple[Photon, ...],
    slots: tuple[F, ...],
    objective: str,
    predecessors: tuple[int, ...] | None = None,
) -> tuple[tuple[object, tuple[int, ...]], tuple[object, tuple[int, ...]], list[tuple[object, tuple[int, ...]]]]:
    """Independent ordered-permutation reference; no subset recurrence."""
    validate(p0, photons, slots)
    n = len(photons)
    pred = predecessors or tuple(0 for _ in photons)
    rows = []
    for order in permutations(range(n)):
        seen = 0
        ok = True
        for i in order:
            if pred[i] & ~seen:
                ok = False
                break
            seen |= 1 << i
        if not ok:
            continue
        total: object = F(0)
        p = p0
        for k, i in enumerate(order):
            rate = phase_rate(p) if objective == "phase" else proper_rate(p)
            total += slots[k] * rate
            p = sub(p, photons[i])
        rows.append((total, order))
    if not rows:
        raise ValueError("precedence constraints have no linear extension")
    return min(rows, key=lambda x: x[0]), max(rows, key=lambda x: x[0]), rows


def direct_cost(
    p0: Vector,
    photons: tuple[Photon, ...],
    slots: tuple[F, ...],
    order: tuple[int, ...],
    objective: str,
):
    """Direct ordered sum used only to test the adjacent-swap identity."""
    total: object = F(0)
    p = p0
    for k, i in enumerate(order):
        rate = phase_rate(p) if objective == "phase" else proper_rate(p)
        total += slots[k] * rate
        p = sub(p, photons[i])
    return total


def interval_bounds(
    p0: Vector,
    photons: tuple[Photon, ...],
    low_slots: tuple[F, ...],
    high_slots: tuple[F, ...],
    predecessors: tuple[int, ...] | None = None,
) -> tuple[F, F]:
    """Sharp bounds under independent rectangular nonnegative slot ranges."""
    if len(low_slots) != len(high_slots) or any(lo < 0 or hi < lo for lo, hi in zip(low_slots, high_slots)):
        raise ValueError("invalid slot intervals")
    low = dp_extrema(p0, photons, low_slots, "phase", predecessors)[0][0]
    high = dp_extrema(p0, photons, high_slots, "phase", predecessors)[1][0]
    return low, high


def name_order(order: Iterable[int], photons: tuple[Photon, ...]) -> str:
    return "".join(photons[i][2] for i in order)


def assert_close(a: object, b: object, tol: str = "1e-10") -> None:
    if abs(mp.mpf(a) - mp.mpf(b)) > mp.mpf(tol):
        raise AssertionError(f"numeric mismatch {a} versus {b}")


def check_registry() -> None:
    path = ROOT / "papers/P064/registry.json"
    reg = json.loads(path.read_text())
    required = {"paper", "revision", "state", "assumptions", "equations"}
    assert set(reg) == required
    assert (reg["paper"], reg["revision"], reg["state"]) == ("P064", 1, "working-paper")
    assumptions = reg["assumptions"]
    assert list(assumptions) == [f"A{i:02d}" for i in range(1, 6)]
    equations = reg["equations"]
    assert [row["id"] for row in equations] == [f"F{i:02d}" for i in range(1, 6)]

    local_known = set(assumptions)
    external: set[str] = set()
    for paper in ("P053", "P057"):
        src = json.loads((ROOT / f"papers/{paper}/registry.json").read_text())
        external.update(f"{paper}/{x['id']}" for x in src["equations"])
        external.update(f"{paper}/{x}" for x in src["assumptions"])
    required_fields = {"id", "model", "status", "parents", "expression", "domain", "check"}
    allowed_status = {"DERIVED", "CONDITIONAL", "COUNTEREXAMPLE", "UNRESOLVED"}
    for row in equations:
        assert set(row) == required_fields
        assert row["status"] in allowed_status and row["parents"]
        for parent in row["parents"]:
            assert parent in local_known or parent in external, f"unresolved parent {parent} in {row['id']}"
        local_known.add(row["id"])
    assert len(equations) == 5


def main() -> None:
    # Independent DP versus all-permutation controls, equal and unequal slots.
    controls = (
        (
            (F(20), F(0)),
            ((F(1), F(1), "a"), (F(2), F(-2), "b"), (F(3), F(3), "c")),
            (F(1), F(1), F(1)),
        ),
        (
            (F(20), F(1)),
            (
                (F(1), F(1), "a"),
                (F(2), F(-2), "b"),
                (F(1), F(-1), "c"),
                (F(2), F(2), "d"),
            ),
            (F(1, 2), F(2), F(3, 2), F(1, 3)),
        ),
    )
    for p0, photons, slots in controls:
        for obj in ("phase", "proper"):
            dmin, dmax = dp_extrema(p0, photons, slots, obj)
            bmin, bmax, rows = brute_extrema(p0, photons, slots, obj)
            assert len(rows) == __import__("math").factorial(len(photons))
            if obj == "phase":
                assert dmin == bmin and dmax == bmax
            else:
                assert_close(dmin[0], bmin[0])
                assert_close(dmax[0], bmax[0])
    print("PASS T01 subset DP matches independent 6- and 24-order enumeration; pre-event slots and final feasibility")

    # Adjacent transposition identity, exact for phase and high precision for tau.
    p0, photons, slots = controls[0]
    for order in permutations(range(3)):
        for k in range(2):
            prefix = p0
            for idx in order[:k]:
                prefix = sub(prefix, photons[idx])
            a, b = order[k], order[k + 1]
            after_a = sub(prefix, photons[a])
            after_b = sub(prefix, photons[b])
            swapped = list(order)
            swapped[k], swapped[k + 1] = swapped[k + 1], swapped[k]
            lhs_phi = direct_cost(p0, photons, slots, order, "phase") - direct_cost(p0, photons, slots, tuple(swapped), "phase")
            rhs_phi = slots[k + 1] * (phase_rate(after_a) - phase_rate(after_b))
            assert lhs_phi == rhs_phi
            lhs_tau = direct_cost(p0, photons, slots, order, "proper") - direct_cost(p0, photons, slots, tuple(swapped), "proper")
            rhs_tau = slots[k + 1] * (proper_rate(after_a) - proper_rate(after_b))
            assert_close(lhs_tau, rhs_tau, "1e-45")
    print("PASS T02 adjacent-swap difference uses only the intervening pre-event slot")

    # Greedy counterexample with three distinct photon four-momenta.
    p0 = F(21), F(-2)
    photons = ((F(4), F(-4), "a"), (F(6), F(-6), "b"), (F(5), F(5), "c"))
    slots = (F(5), F(1), F(6))
    exact_min, exact_max, rows = brute_extrema(p0, photons, slots, "phase")
    greedy_first = min(range(3), key=lambda i: phase_rate(sub(p0, photons[i])))
    greedy_rows = [row for row in rows if row[1][0] == greedy_first]
    greedy_best = min(greedy_rows, key=lambda x: x[0])
    assert name_order(exact_min[1], photons) == "bac"
    assert exact_min[0] == F(172178, 1155)
    assert exact_max[0] == F(134455, 714)
    assert name_order((greedy_first,), photons) == "c"
    assert name_order(greedy_best[1], photons) == "cba"
    assert greedy_best[0] == F(296327, 1680)
    assert greedy_best[0] - exact_min[0] == F(72107, 2640) > 0
    dp_min, dp_max = dp_extrema(p0, photons, slots, "phase")
    assert dp_min == exact_min and dp_max == exact_max
    print("PASS T03 greedy counterexample: bac=172178/1155 < best c-first cba=296327/1680")

    # Partial order and independent timing intervals; reject cycles and null final state.
    pred = (0, 0, 1 << 0)  # a must precede c
    dmin, dmax = dp_extrema(p0, photons, slots, "phase", pred)
    bmin, bmax, rows = brute_extrema(p0, photons, slots, "phase", pred)
    assert dmin == bmin and dmax == bmax
    assert {name_order(order, photons) for _, order in rows} == {"abc", "acb", "bac"}
    assert (dmin[0], dmax[0]) == (F(172178, 1155), F(134455, 714))
    low, high = interval_bounds(
        p0, photons,
        (F(49, 10), F(9, 10), F(59, 10)),
        (F(51, 10), F(11, 10), F(61, 10)),
        pred,
    )
    assert (low, high) == (F(239381, 1650), F(919607, 4760))
    try:
        dp_extrema(p0, photons, slots, "phase", (2, 1, 0))
        raise AssertionError("cyclic precedence unexpectedly accepted")
    except ValueError as exc:
        assert "no linear extension" in str(exc)
    try:
        validate((F(6), F(0)), ((F(3), F(3), "a"), (F(3), F(-3), "b")), (F(1), F(1)))
        raise AssertionError("zero final target unexpectedly accepted")
    except ValueError as exc:
        assert "future timelike" in str(exc)
    try:
        validate((F(6), F(0)), ((F(3), F(3), "a"),), (F(1),))
        raise AssertionError("positive null final target unexpectedly accepted")
    except ValueError as exc:
        assert "future timelike" in str(exc)
    print("PASS T04 precedence extrema, exact interval-slot bounds, cycle and null-final rejection")

    # One-channel order sensor in its declared noiseless sampled class.
    names = {name_order(order, photons) for _, order in rows}
    all_rows = brute_extrema(p0, photons, slots, "phase")[2]
    final_states, records = set(), set()
    for _, order in all_rows:
        point = p0
        record = []
        for i in order:
            point = sub(point, photons[i])
            record.append(point[1])
        final_states.add(point)
        records.add(tuple(record))
    assert len(records) == 6
    phase_values = {value for value, _ in all_rows}
    assert final_states == {(F(6), F(3))} and len(phase_values) == 6
    p_after_first = {sub(p0, photons[i])[1] for i in range(3)}
    assert p_after_first == {F(2), F(4), F(-7)}
    assert len(names) == 3  # only the partial-order subset above
    print("PASS T05 common final momentum hides order; one timestamped signed-p channel after each pulse resolves it")

    check_registry()
    print("PASS R111 registry has five ordered formula IDs and valid local/external parents")


if __name__ == "__main__":
    main()
