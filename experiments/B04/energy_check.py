"""Independent finite controls for the B04 energy recipe family."""

from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import sympy as sp
from families.energy import RECIPES


ALLOWED_OPERATIONS = {
    "invert", "differentiate", "integrate", "substitute", "break",
    "eliminate", "normalize", "expand", "limit", "dual", "dimensions",
    "bound", "remove", "propagate", "map",
}
EXPECTED_PRIMARY_IDS = [
    "P070/F01", "P070/F02", "P070/F03", "P070/F04", "P070/F05",
    "P018/F03", "P044/F01", "P044/F02", "P061/F02", "P061/F03",
]


def require(condition: bool, label: str) -> None:
    if not condition:
        raise AssertionError(label)


def close(actual: float, expected: float, label: str, tol: float = 1e-11) -> None:
    if not math.isclose(actual, expected, rel_tol=tol, abs_tol=tol):
        raise AssertionError(f"{label}: {actual!r} != {expected!r}")


def check_package_shape_and_residuals() -> None:
    expected_keys = {
        "key", "inputs", "operation", "units", "domain", "fixed",
        "boundary", "claim", "limits", "compute",
    }
    require(len(RECIPES) == 10, "expected ten energy recipes")
    require([item["inputs"][0] for item in RECIPES] == EXPECTED_PRIMARY_IDS,
            "primary source IDs or order changed")
    require(len({item["key"] for item in RECIPES}) == 10, "duplicate recipe key")
    require(len({item["inputs"][0] for item in RECIPES}) == 10,
            "duplicate primary source ID")
    for item in RECIPES:
        require(set(item) == expected_keys, f"schema fields differ for {item['key']}")
        require(item["operation"] in ALLOWED_OPERATIONS,
                f"unsupported operation in {item['key']}")
        require(all(isinstance(item[name], str) and item[name].strip()
                    for name in ("units", "domain", "fixed", "boundary", "claim", "limits")),
                f"empty premise field in {item['key']}")
        require(len(item["inputs"]) == len(set(item["inputs"])),
                f"duplicate source input in {item['key']}")
        if item["operation"] in {"map", "substitute"}:
            require(len(set(item["inputs"])) >= 2,
                    f"comparison operation lacks distinct IDs: {item['key']}")
        result, residuals = item["compute"]()
        require(isinstance(result, sp.Basic), f"non-SymPy result: {item['key']}")
        require(isinstance(residuals, dict) and residuals,
                f"missing residuals: {item['key']}")
        require(all(isinstance(name, str) and isinstance(value, sp.Basic)
                    for name, value in residuals.items()),
                f"invalid residual type: {item['key']}")
        for name, value in residuals.items():
            simplified = sp.simplify(value)
            require(simplified == 0, f"nonzero residual {item['key']}:{name}={simplified}")


def check_independent_controls() -> None:
    # P070/F01-F05: one explicit chain of independently evaluated values.
    M, U, Q = 10.0, 8.0, 4.0
    lam, beta = 0.75, 0.6
    gamma = 1.0 / math.sqrt(1.0 - beta * beta)
    q = 3.0
    f = lambda mass, mom: math.sqrt(mass * mass + mom * mom)
    h = lambda u, mass, mom: u - mass + f(mass, mom)
    close(h(U, M, q), U - M + math.sqrt(M * M + q * q), "F01 state law")
    close(q / f(M, q), 3.0 / math.sqrt(109.0), "F02 velocity ratio")

    # P070/F03 certificate endpoints and the exact common-inertia point.
    k_h, k_a = 0.8, 0.8
    close(1.0 / k_h - 1.0, 0.25, "F03 heavy-side mismatch")
    close(1.0 - k_a, 0.2, "F03 affine-side mismatch")
    require((1.0 / k_h - 1.0) + (1.0 - k_a) > 0.0,
            "unequal coefficients should have positive mismatch defect")
    close((1.0 / 1.0 - 1.0) + (1.0 - 1.0), 0.0,
          "F03 common-inertia limit")

    mnew = M + lam * Q
    fixed_p_direct = (1.0 - lam) * Q + f(mnew, q) - f(M, q)
    fixed_p_rational = (1.0 - lam) * Q + lam * Q * (2 * M + lam * Q) / (f(mnew, q) + f(M, q))
    close(fixed_p_direct, fixed_p_rational, "F04 fixed-p rationalization")
    fixed_v_direct = h(U + Q, mnew, gamma * beta * mnew) - h(U, M, gamma * beta * M)
    close(fixed_v_direct, Q * (1.0 + lam * (gamma - 1.0)), "F04 fixed-v response")
    delta_p_times_c = gamma * beta * lam * Q
    close(delta_p_times_c / (gamma * beta), lam * Q, "F04 momentum ledger")

    X = delta_p_times_c / (gamma * beta)
    close(X / Q, lam, "F05 exact inverse")
    # P018/F03 specialization at lambda=1, with positive endpoint masses.
    full_gain = f(M + Q, q) - f(M, q)
    full_rational = Q * (2 * M + Q) / (f(M + Q, q) + f(M, q))
    close(full_gain, full_rational, "P018 fixed-p receiver identity")
    close(gamma * Q, 5.0, "P018 fixed-v receiver identity")
    _, fixed_v_recipe, delta_q_recipe = RECIPES[3]["compute"]()[0]
    by_name = {symbol.name: symbol for symbol in fixed_v_recipe.free_symbols}
    for symbol in delta_q_recipe.free_symbols:
        by_name[symbol.name] = symbol
    at_rest = {by_name["Q"]: Q, by_name["lambda"]: lam, by_name["beta"]: 0}
    close(float(fixed_v_recipe.subs(at_rest)), Q, "recipe fixed-v rest limit")
    close(float(delta_q_recipe.subs(at_rest)), 0.0, "recipe momentum rest limit", tol=0.0)

    # P044/F01: direct affine gap at fixed q equals the secant response.
    mass, gap, share, q0 = 5.0, 2.0, 0.25, 3.0
    mass_new = mass + (1.0 - share) * gap
    e0, e1 = f(mass, q0), f(mass_new, q0)
    direct_response = (share * gap + e1 - e0) / gap
    secant_response = share + (1.0 - share) * (mass_new + mass) / (e1 + e0)
    close(direct_response, secant_response, "P044/F01 fixed-p secant")

    # P044/F02: explicit matched-speed action increment, not a fixed-p gap.
    g = 1.0 / math.sqrt(1.0 - beta * beta)
    dq = g * beta * (1.0 - share) * gap
    dh = share * gap + g * (1.0 - share) * gap
    close((dh - beta * dq) / gap,
          share + (1.0 - share) / g, "P044/F02 matched-speed phase")
    close(share + (1.0 - share) / g, 0.85, "P044/F02 finite beta control")

    # P061/F02-F03: fixed-p mass gap, derivative, curvature and midpoint bound.
    c, p, ma, mb = 2.0, 3.0, 1.0, 2.0
    energy = lambda mass: c * c * math.sqrt(mass * mass + (p / c) ** 2)
    delta_e = energy(mb) - energy(ma)
    close(delta_e, 10.0 - 2.0 * math.sqrt(13.0), "P061/F02 fixed-p endpoints")
    mid = (ma + mb) / 2.0
    d1 = c * c * mid / math.sqrt(mid * mid + (p / c) ** 2)
    curvature_at_a = c * c * (p / c) ** 2 / (ma * ma + (p / c) ** 2) ** 1.5
    bound = curvature_at_a * (mb - ma) ** 2 / 8.0
    midpoint_error = abs(delta_e - (mb - ma) * d1)
    require(midpoint_error <= bound + 1e-12, "P061/F03 midpoint remainder bound")
    # Sample the interval to independently confirm the declared curvature maximum.
    for j in range(101):
        mass = ma + (mb - ma) * j / 100.0
        curvature = c * c * (p / c) ** 2 / (mass * mass + (p / c) ** 2) ** 1.5
        require(curvature <= curvature_at_a + 1e-12,
                "P061/F03 curvature maximum moved off lower endpoint")


def check_forbidden_selections_fail() -> None:
    # Small independent allowlist model: unknown recipe IDs and arbitrary
    # operation strings are not accepted as formula requests.
    by_key = {item["key"]: item for item in RECIPES}

    def select(key: str, operation: str | None = None):
        if key not in by_key:
            raise ValueError("unregistered recipe")
        if operation is not None and operation != by_key[key]["operation"]:
            raise ValueError("operation does not match registered recipe")
        if operation is not None and operation not in ALLOWED_OPERATIONS:
            raise ValueError("unsupported operation")
        return by_key[key]

    for key, operation in (("energy.free_form", "map"),
                           ("energy.kinetic_law", "differentiate arbitrary text")):
        try:
            select(key, operation)
        except ValueError:
            pass
        else:
            raise AssertionError(f"forbidden request accepted: {key}/{operation}")
    # A registered recipe's compute callback accepts no user-supplied algebra.
    try:
        RECIPES[0]["compute"]("U + injected_expression")
    except TypeError:
        pass
    else:
        raise AssertionError("compute accepted a user expression")


if __name__ == "__main__":
    check_package_shape_and_residuals()
    check_independent_controls()
    check_forbidden_selections_fail()
    print("B04 energy: 10 recipes, all residuals and independent controls PASS")
