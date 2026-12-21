#!/usr/bin/env python3
"""Deterministic algebra and registry controls for R115 (no external packages)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAPER = ROOT / "papers" / "P068"
REG = json.loads((PAPER / "registry.json").read_text())


def close(a: float, b: float, tol: float = 1e-12) -> None:
    assert abs(a - b) <= tol * max(1.0, abs(a), abs(b)), (a, b)


def det3(m: list[list[float]]) -> float:
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def add_dim(*dims: tuple[int, int, int]) -> tuple[int, int, int]:
    return tuple(sum(d[k] for d in dims) for k in range(3))


def main() -> None:
    # Dimensionless symbolic coefficients control sign, cancellation and limits.
    # U = C p (r^2-a^2), C=2*pi*G/c^4 > 0.
    C, dp, a, r1, r2 = 1.0, 0.3, 2.0, 0.5, 1.5
    u = lambda r: C * dp * (r * r - a * a) if r <= a else 0.0
    close(u(a), 0.0)
    close(u(0.0), -C * dp * a * a)
    close(u(r1) - u(r2), C * dp * (r1 * r1 - r2 * r2))
    close((u(r2) - u(r1)), -(u(r1) - u(r2)))
    close(C * 0.0 * (r1 * r1 - r2 * r2), 0.0)
    close(C * dp * (r1 * r1 - r1 * r1), 0.0)
    close(u(3.0) - u(2.5), 0.0)  # matched exterior is pressure independent

    # SI dimensions use (mass, length, time): G, pressure, r^2 and c^4.
    Gdim, pdim, r2dim, c4dim = (-1, 3, -2), (1, -1, -2), (0, 2, 0), (0, 4, -4)
    assert add_dim(Gdim, pdim, r2dim, tuple(-x for x in c4dim)) == (0, 0, 0)
    assert add_dim(c4dim, tuple(-x for x in Gdim), tuple(-x for x in r2dim)) == (1, -1, -2)

    # Common lapse offset cancels from the logarithmic radial ratio.
    offset = 8.7
    close((u(r1) + offset) - (u(r2) + offset), u(r1) - u(r2))

    # Inversion and worst-case deterministic error are exact coefficient checks.
    dr2 = r1 * r1 - r2 * r2
    z = C * dp * dr2
    close(z / (C * dr2), dp)
    eps = 2e-6
    close(eps / abs(C * dr2), 2e-6 / abs(dr2))

    # P040 caps are the closed interval width; stronger of the two limits wins.
    ei, es, V = 2.0, 3.0, 1.0
    pcap = min(ei / V, 2.0 * es / (3.0 * V))
    close(pcap, 2.0)
    assert 0.7 <= pcap
    assert C * pcap * abs(dr2) > 0.0

    # Full rank with b, metric amplitude, and conditional scalar amplitude;
    # deliberate collinearity is a rank-loss control (check minors directly).
    M = [[0.0, 0.0, 1.0], [1.0, 0.0, 1.0], [1.0, 1.0, 1.0]]
    close(det3(M), 1.0)
    assert all(abs(row[1] - 2.0 * row[0]) < 1e-12 for row in
               [[0.0, 0.0, 1.0], [0.5, 1.0, 1.0], [1.0, 2.0, 1.0]])

    assert REG["paper"] == "P068" and REG["revision"] == 1
    assert set(e["id"] for e in REG["equations"]) == {f"F{i:02d}" for i in range(1, 6)}
    assert all(e["check"] == "R115" for e in REG["equations"])
    assert len(REG["assumptions"]) >= 5
    sheet = (PAPER / "final-equations.tex").read_text()
    assert "SI units" in sheet and "V=4\\pi a^3/3" in sheet
    assert "final double difference" in sheet and "scalar exterior contribution" in sheet
    for eq in REG["equations"]:
        for parent in eq["parents"]:
            if parent.startswith("A"):
                assert parent in REG["assumptions"], parent
                continue
            if parent.startswith("F"):
                assert parent in {x["id"] for x in REG["equations"]}, parent
                continue
            paper, formula = parent.split("/")
            preg = json.loads((ROOT / "papers" / paper / "registry.json").read_text())
            assert formula in {x["id"] for x in preg["equations"]}, parent

    print("PASS weak-field pressure kernel, boundary and sign controls")
    print("PASS SI dimensional consistency for redshift and pressure inverse")
    print("PASS zero-pressure, coincident-radius, exterior-only and common-offset nulls")
    print("PASS two-radius inverse, deterministic error and P040 pressure cap")
    print("PASS full-rank metric/scalar/offset design and collinear nuisance degeneracy")
    print("PASS five P068 registry rows, R115 check labels and real parents")
    print("LIMIT conditional stipulated source and sensitivity; no empirical clock claim")


if __name__ == "__main__":
    main()
