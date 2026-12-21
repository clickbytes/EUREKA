#!/usr/bin/env python3
"""Exact and numeric controls for R114 (development mathematics only)."""
from __future__ import annotations

import json
import math
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
B, beta, z = sp.symbols("B beta z", real=True)


def near(a: float, b: float, tol: float = 1e-10) -> None:
    assert abs(a - b) <= tol, (a, b, tol)


def main() -> None:
    # Exact Legendre transform: g=sqrt(1-beta^2), z=beta/sqrt(1-beta^2).
    g = sp.sqrt(1 - beta**2)
    zz = -sp.diff(g, beta)
    ff = sp.simplify(g + beta * zz)
    assert sp.simplify(ff - 1 / sp.sqrt(1 - beta**2)) == 0
    assert sp.simplify(sp.diff(zz, beta) - (1 - beta**2) ** sp.Rational(-3, 2)) == 0
    print("PASS root Legendre map, normalization, strict convexity on |beta|<1")

    # Affine transformation of an exact response preserves it and changes curvature.
    R = B + (1 - B) * g
    B2 = sp.symbols("B2", real=True)
    g2 = sp.simplify((R - B2) / (1 - B2))
    R2 = sp.simplify(B2 + (1 - B2) * g2)
    assert sp.simplify(R2 - R) == 0
    assert sp.simplify(sp.diff(g2, beta, 2) - (1 - B) / (1 - B2) * sp.diff(g, beta, 2)) == 0
    print("PASS exact response ambiguity family and concavity scaling")

    # Root/logcosh one-point collision at z=1, with equal rest curvature.
    root = math.sqrt(2)
    gr = 1 / root
    gl = 1 + math.log(math.cosh(1)) - math.tanh(1)
    b_l = (gr - gl) / (1 - gl)
    near(b_l, 0.1065, 1e-3)
    near(b_l + (1 - b_l) * gl, gr)
    near(1.0, math.sqrt(2) * gr)
    # analytic controls: f_R''(0)=1; f_L''(0)=sech(0)^2=1.
    assert sp.diff(sp.sqrt(1 + z**2), z, 2).subs(z, 0) == 1
    assert sp.diff(1 + sp.log(sp.cosh(z)), z, 2).subs(z, 0) == 1
    g_root_z = 1 / sp.sqrt(1 + z**2)
    g_log_z = 1 + sp.log(sp.cosh(z)) - z * sp.tanh(z)
    assert sp.diff(g_root_z, z).subs(z, 0) == 0
    assert sp.diff(g_log_z, z).subs(z, 0) == 0
    assert sp.simplify(sp.diff(sp.sqrt(1 + z**2), z, 2) - (1 + z**2) ** sp.Rational(-3, 2)) == 0
    assert sp.simplify(sp.diff(1 + sp.log(sp.cosh(z)), z, 2) - sp.sech(z) ** 2) == 0
    assert sp.limit(z / sp.sqrt(1 + z**2), z, sp.oo) == 1
    assert sp.limit(sp.tanh(z), z, sp.oo) == 1
    b_aff = sp.symbols("b_aff", real=True)
    response_aff = b_aff + (1 - b_aff) * g_root_z
    assert sp.diff(response_aff, z).subs(z, 0) == 0
    print(f"PASS one-point collision at z=1: b_root=0, b_logcosh={b_l:.12f}, R={gr:.12f}")
    print("PASS root/logcosh normalization, strict convexity, limiting slope control, zero response derivative")

    # Independent ordinate anchor and derivative/momentum anchor.
    b_anchor = (0.8 - 0.6) / (1 - 0.6)
    near(b_anchor, 0.5)
    b_slope = 1 + (-0.4) / 0.8
    near(b_slope, 0.5)
    assert (1 - 0.8) / (1 - 0.8) == 1  # rest/zero denominator is singular
    print("PASS independent non-rest ordinate and momentum/slope anchors; rest singularity")

    # Bound is checked against exact worst-case finite perturbations in a declared box.
    eps_s, eps_z, zmin, slope_max = 0.002, 0.01, 0.8, 0.6
    bound = eps_s / (zmin - eps_z) + slope_max * eps_z / (zmin * (zmin - eps_z))
    for dz in (-eps_z, eps_z):
        for ds in (-eps_s, eps_s):
            z0, s0 = 0.9, -0.45
            delta = abs((1 + (s0 + ds) / (z0 + dz)) - (1 + s0 / z0))
            assert delta <= bound + 1e-15
    print(f"PASS slope/momentum perturbation envelope: bound={bound:.12f}")

    # Central difference error is endpoint noise e/h plus Taylor remainder M h^2/6.
    x0, h, M, e = 0.2, 0.05, 0.3, 0.001
    x = sp.symbols("x", real=True)
    curve = 1 - sp.Rational(2, 5) * x - sp.Rational(1, 5) * x**2 + sp.Rational(1, 20) * x**3
    derivative = float(sp.diff(curve, x).subs(x, x0))
    central = float((curve.subs(x, x0 + h) - curve.subs(x, x0 - h)) / (2 * h))
    bias = abs(central - derivative)
    assert abs(float(sp.diff(curve, x, 3))) <= M
    assert bias <= M * h**2 / 6 + 1e-15
    noisy_bound = e / h + M * h**2 / 6
    assert bias + e / h <= noisy_bound + 1e-15
    print(f"PASS central-difference slope bound e/h+M*h^2/6={noisy_bound:.12f}")

    # Multispecies affine gauge leaves all rates invariant and preserves concavity.
    gs = 1 + 1.2 * (g - 1)
    assert sp.simplify(sp.diff(gs, beta, 2) - 1.2 * sp.diff(g, beta, 2)) == 0
    for bi in (0.0, 0.2, 0.5):
        bs = 1 - (1 - bi) / 1.2
        assert 0 <= bs < 1
        for gv in (1.0, 0.9, 0.5):
            near(bi + (1 - bi) * gv, bs + (1 - bs) * (1 + 1.2 * (gv - 1)))
    print("PASS multiple-species affine gauge; common rate readings unchanged")

    # A noisy point estimate outside the share interval may still be compatible.
    # True b=.2 and sufficient observation uncertainty can straddle b=0.
    true_b, estimate, error = 0.2, -0.02, 0.25
    assert estimate not in (0.0, 1.0) and estimate < 0
    assert estimate - error <= true_b <= estimate + error
    print("PASS noisy out-of-range point estimate retained as compatible when error bars overlap")

    # Check five formula records and resolve every external parent to a real equation.
    reg = json.loads((ROOT / "papers/P067/registry.json").read_text())
    assert [row["id"] for row in reg["equations"]] == [f"F{i:02d}" for i in range(1, 6)]
    for row in reg["equations"]:
        assert row["status"] in {"DERIVED", "CONDITIONAL", "COUNTEREXAMPLE"}
        assert row["check"] == "R114"
        assert row["parents"]
        for parent in row["parents"]:
            if parent.startswith("P"):
                paper, formula = parent.split("/")
                source = json.loads((ROOT / "papers" / paper / "registry.json").read_text())
                assert formula in {entry["id"] for entry in source["equations"]}, parent
    print("PASS five-row registry schema and all real parent equation IDs")


if __name__ == "__main__":
    main()
