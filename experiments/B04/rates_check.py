"""Independent exact and finite controls for the B04 response family."""

from __future__ import annotations

import math
import sys
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

from families import rates  # noqa: E402


KEYS = {
    "key",
    "inputs",
    "operation",
    "units",
    "domain",
    "fixed",
    "boundary",
    "claim",
    "limits",
    "compute",
}
OPERATIONS = {
    "invert",
    "differentiate",
    "integrate",
    "substitute",
    "break",
    "eliminate",
    "normalize",
    "expand",
    "limit",
    "dual",
    "dimensions",
    "bound",
    "remove",
    "propagate",
    "map",
}


def near(actual: float, expected: float, tolerance: float = 1e-12) -> None:
    assert abs(actual - expected) <= tolerance, (actual, expected)


def assert_close_zero(value: sp.Basic) -> None:
    assert sp.simplify(value) == 0, value


def valid_share(value: float) -> bool:
    return 0 <= value < 1


def valid_curvature(value: float) -> bool:
    return value > 0


def valid_scale(value: float) -> bool:
    return 0 < value <= 1


def valid_interval(left: float, right: float) -> bool:
    return left < right


def valid_gauge(shares: tuple[float, ...], scale: float) -> bool:
    return scale > 0 and all(valid_share(1 - (1 - b) / scale) for b in shares)


def valid_calibration(z_min: float, eps_z: float, h: float) -> bool:
    return z_min > eps_z >= 0 and h > 0


def check_contract() -> None:
    assert len(rates.RECIPES) == 10
    assert all(set(recipe) == KEYS for recipe in rates.RECIPES)
    assert len({recipe["key"] for recipe in rates.RECIPES}) == 10
    assert len({recipe["inputs"][0] for recipe in rates.RECIPES}) == 10
    assert all(recipe["operation"] in OPERATIONS for recipe in rates.RECIPES)
    assert all(
        isinstance(recipe[field], str) and recipe[field].strip()
        for recipe in rates.RECIPES
        for field in ("units", "domain", "fixed", "boundary", "claim", "limits")
    )
    assert all(recipe["inputs"] for recipe in rates.RECIPES)
    assert len(set(rates.RECIPES[7]["inputs"])) >= 2  # substitute
    assert len(set(rates.RECIPES[4]["inputs"])) >= 2  # map
    assert [r["inputs"][0] for r in rates.RECIPES[:5]] == [
        "P046/F01",
        "P067/F01",
        "P067/F04",
        "P022/F03",
        "P067/F05",
    ]
    assert all(
        set(rates.RECIPES[i]["inputs"]) & set(rates.RECIPES[i + 1]["inputs"])
        for i in range(4)
    )
    # Unsupported operations and free-form expression evaluation are rejected by contract.
    assert "eval" not in OPERATIONS
    assert "execute" not in OPERATIONS
    assert all(isinstance(r["compute"], type(check_contract)) for r in rates.RECIPES)

    for recipe in rates.RECIPES:
        result, residuals = recipe["compute"]()
        assert isinstance(result, sp.Basic)
        assert isinstance(residuals, dict) and residuals
        assert all(isinstance(name, str) and isinstance(v, sp.Basic) for name, v in residuals.items())
        for residual in residuals.values():
            assert_close_zero(residual)


def check_legendre_dual() -> None:
    # Independent optimization of beta*z + 1-beta^2/2 on the real line.
    for z_value in (-2.0, -0.5, 0.0, 1.5, 4.0):
        beta_star = z_value
        value = beta_star * z_value + 1 - beta_star**2 / 2
        near(value, 1 + z_value**2 / 2)
        assert (beta_star + 1e-4) * z_value + 1 - (beta_star + 1e-4) ** 2 / 2 < value


def check_share_reconstruction_and_curvature() -> None:
    b, kappa, beta = 0.25, 2.0, 0.5
    R = 1 - kappa * beta**2 / 2
    R_prime = -kappa * beta
    g_b = (R - b) / (1 - b)
    z_b = -R_prime / (1 - b)
    f_b = g_b + beta * z_b
    near(b + (1 - b) * g_b, R)
    near(f_b, 1 + kappa * beta**2 / (2 * (1 - b)))
    near((1 - b) / kappa, -(1 - b) / (-kappa))

    # The covered energy is checked only on the sampled beta values.
    for beta in (0.0, 0.2, 0.7):
        R = 1 - kappa * beta**2 / 2
        Rp = -kappa * beta
        f = (R - b - beta * Rp) / (1 - b)
        z = -Rp / (1 - b)
        near(f, 1 + kappa * beta**2 / (2 * (1 - b)))
        near(z, kappa * beta / (1 - b))

    # Branch/domain guards: b=1 is singular; negative shares are outside the contract.
    assert valid_share(b)
    assert not valid_share(1.0)
    assert not valid_share(-0.01)
    assert valid_curvature(kappa)
    assert not valid_curvature(0.0)


def check_observed_norm() -> None:
    b = 0.4
    for z in (0.0, 0.1, 0.7, 1.25, 3.0):
        root = math.sqrt(1 + (1 - b) ** 2 * z**2)
        f = 1 + (root - 1) / (1 - b)
        beta = (1 - b) * z / root
        response = 1 / root
        near(f, 1 + (root - 1) / (1 - b))
        near(beta**2 + response**2, 1)
        near(response, b + (1 - b) * (f - z * beta))
    assert not valid_share(1.0)  # no division by 1-b at the excluded b=1 endpoint


def check_species_gauge() -> None:
    g, shares, scale = 0.61, (0.2, 0.5), 1.2
    transformed = tuple(1 - (1 - b) / scale for b in shares)
    assert valid_gauge(shares, scale) and all(0 <= b < 1 for b in transformed)
    g_scaled = 1 + scale * (g - 1)
    for b, b_scaled in zip(shares, transformed):
        near(b + (1 - b) * g, b_scaled + (1 - b_scaled) * g_scaled)

    # A positive scale alone is insufficient: transformed shares must remain admissible.
    bad_scale = 0.5
    bad_share = 1 - (1 - shares[0]) / bad_scale
    assert bad_scale > 0 and not valid_share(bad_share)


def check_secant_and_one_point_anchor() -> None:
    beta1, beta2 = 0.0, 1.0
    g = lambda beta: 1 - beta**2 / 2
    z1, z2 = beta1, beta2
    secant = -(g(beta2) - g(beta1)) / (beta2 - beta1)
    near(secant, 0.5)
    assert z1 < secant < z2
    assert not valid_interval(beta1, beta1)  # collapsed endpoints do not define a secant.

    g_root = 1 / math.sqrt(2)
    g_logcosh = 1 + math.log(math.cosh(1)) - math.tanh(1)
    denominator = 1 - g_logcosh
    assert denominator != 0
    b_logcosh = (g_root - g_logcosh) / denominator
    near(b_logcosh + (1 - b_logcosh) * g_logcosh, g_root)
    near(b_logcosh, 0.1065, 2e-4)
    assert 0 < b_logcosh < 1
    # This is a one-point, post hoc development match; it does not match the curves globally.
    root_at_three = 1 / math.sqrt(1 + 3**2)
    logcosh_rate_at_three = 1 + math.log(math.cosh(3)) - 3 * math.tanh(3)
    near(root_at_three, 1 / math.sqrt(10))
    assert abs((b_logcosh + (1 - b_logcosh) * logcosh_rate_at_three) - root_at_three) > 0.05


def check_calibration_bound() -> None:
    e, h, M, z_min, eps_z, S = 1e-4, 0.1, 0.2, 0.8, 0.03, 0.9
    eps_s = e / h + M * h**2 / 6
    bound = eps_s / (z_min - eps_z) + S * eps_z / (z_min * (z_min - eps_z))
    assert valid_calibration(z_min, eps_z, h)
    assert not valid_calibration(0.03, 0.03, h)
    assert not valid_calibration(z_min, eps_z, 0.0)

    # Independent finite-difference control R(x)=0.7+0.2x+0.01x^3 has |R'''|=0.06.
    h_fd, e_fd, third_bound = 0.1, 2e-5, 0.06
    response = lambda x: 0.7 + 0.2 * x + 0.01 * x**3
    center = 0.3
    exact_slope = 0.2 + 0.03 * center**2
    endpoint_error = e_fd
    measured = (response(center + h_fd) + endpoint_error - response(center - h_fd) + endpoint_error) / (2 * h_fd)
    slope_budget = e_fd / h_fd + third_bound * h_fd**2 / 6
    assert abs(measured - exact_slope) <= slope_budget + 1e-14

    # Perturb both slope and momentum inside the declared margins.
    true_z, true_slope = 1.0, 0.3
    slope_error, z_error = 5e-4, 0.02
    delta_b = abs((1 + (true_slope + slope_error) / (true_z + z_error)) - (1 + true_slope / true_z))
    near(1 + true_slope / true_z, 1.3)
    assert delta_b <= bound
    assert not valid_calibration(z_min, z_min, h)  # zero denominator margin is unsupported.


def check_noisy_box_projection() -> None:
    # Two-cell feasible block: both strict margins are positive.
    h0, h1 = 0.4, 0.6
    z0, z1, z2, k = 0.0, 0.5, 1.2, 0.6
    L = h0 * z0 + h1 * z1
    U = h0 * z1 + h1 * z2
    lower0, upper0, lower2, upper2 = 0.98, 0.99, 0.57, 0.59
    lower_margin = upper0 - lower2 - k * L
    upper_margin = k * U - (lower0 - upper2)
    assert lower_margin > 0 and upper_margin > 0

    # Negative control: adjacent cells can pass while the contiguous block fails.
    # This reproduces the P072/F05 synthetic shared-node pattern, not a physical datum.
    beta = (0.0, 0.4, 0.8)
    z = (0.0, 1.0, 2.0)
    boxes = ((1.0, 1.0), (0.95, 1.30), (0.90, 0.90))
    k_bad = 0.5
    assert valid_scale(k_bad) and not valid_scale(0.0)
    for i in range(2):
        width = beta[i + 1] - beta[i]
        cell_L = width * z[i]
        cell_U = width * z[i + 1]
        lo_i, hi_i = boxes[i]
        lo_next, hi_next = boxes[i + 1]
        assert hi_i - lo_next > k_bad * cell_L
        assert lo_i - hi_next < k_bad * cell_U
    long_L = (beta[1] - beta[0]) * z[0] + (beta[2] - beta[1]) * z[1]
    assert boxes[0][1] - boxes[2][0] <= k_bad * long_L
    assert not (0 < 0.0)  # k=0 is outside the stipulated positive scale branch.


def main() -> None:
    checks = (
        check_contract,
        check_legendre_dual,
        check_share_reconstruction_and_curvature,
        check_observed_norm,
        check_species_gauge,
        check_secant_and_one_point_anchor,
        check_calibration_bound,
        check_noisy_box_projection,
    )
    for check in checks:
        check()
        print(f"PASS {check.__name__}")
    print("PASS rates family: ten distinct primary IDs, linked first five, exact residuals, finite controls, and domain negatives")


if __name__ == "__main__":
    main()
