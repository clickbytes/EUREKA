"""Exact symbolic controls for the B05 cross-project clock trace."""

import json
import sys
from pathlib import Path

import sympy as s


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

from analytical_clock import trace  # noqa: E402


def zero(value):
    reduced = s.simplify(s.together(value))
    assert reduced == 0, reduced


def check_trace_contract():
    rows = trace()
    assert [row["id"] for row in rows] == [f"CLK{i:02}" for i in range(1, 6)]
    assert [row["operation"] for row in rows] == ["OP05", "OP02", "OP09", "OP09", "OP07"]
    expected_keys = {"id", "operation", "expression", "conditions", "parents", "hypothetical", "residuals"}
    allowed_parents = {f"CLK{i:02}" for i in range(1, 6)} | {"SEED.H", "TM.R", "STO.E"}
    for row in rows:
        assert set(row) == expected_keys
        assert isinstance(row["expression"], str) and row["expression"]
        assert row["conditions"] and all(isinstance(item, str) and item for item in row["conditions"])
        assert all(parent in allowed_parents for parent in row["parents"])
        assert isinstance(row["hypothetical"], bool)
        assert row["hypothetical"] is True
        assert row["residuals"] and all(value == "0" for value in row["residuals"].values())
    assert json.loads(json.dumps(rows)) == rows
    assert {"SEED.H", "STO.E"}.issubset(rows[0]["parents"])
    assert "TM.R" in rows[1]["parents"]
    assert "P022/F03" in rows[4]["conditions"][1]
    assert "P071/F03" in rows[4]["conditions"][1]


def check_homogeneous_differentials():
    U, c = s.symbols("U c", positive=True)
    p = s.symbols("p", real=True)
    z = s.symbols("z", real=True)
    z_expr = p * c / U
    F = s.Function("f")
    H = U * F(z_expr)
    beta = s.diff(F(z), z).subs(z, z_expr)
    g = (F(z) - z * s.diff(F(z), z)).subs(z, z_expr)
    zero(s.diff(H, p) - c * beta)
    zero(s.diff(H, U) - g)

    E = s.sqrt(U**2 + (p * c) ** 2)
    f_root_symbol = s.sqrt(1 + z**2)
    f_root = f_root_symbol.subs(z, z_expr)
    H_root = U * f_root
    gamma = E / U
    zero(H_root - E)
    zero(s.diff(H_root, p) - c**2 * p / E)
    zero(s.diff(H_root, U) - 1 / gamma)
    zero((f_root_symbol - z * s.diff(f_root_symbol, z)).subs(z, z_expr) - 1 / gamma)


def check_conditional_inverse_and_source_match():
    k = s.symbols("k", positive=True)
    z = s.symbols("z", real=True)
    h = s.sqrt(1 + (k * z) ** 2)
    f = 1 + (h - 1) / k
    beta = s.diff(f, z)
    response = 1 / h
    g = f - z * beta
    zero(beta - k * z / h)
    zero(beta**2 + response**2 - 1)
    zero(response - (1 - k + k * g))
    zero(s.diff(f, z, 2) - k / h**3)
    assert s.simplify(s.diff(f, z, 2) > 0) is s.true

    # P071 coordinates x=kz, y=1+k(f-1), s=dy/dx and R=y-xs.
    x = s.symbols("x", real=True)
    h_x = s.sqrt(1 + x**2)
    y = h_x
    s_x = s.diff(y, x)
    R_x = s.simplify(y - x * s_x)
    zero(s.simplify(y.subs(x, k * z) - (1 + k * (f - 1))))
    zero(s.simplify(s_x.subs(x, k * z) - beta))
    zero(s.simplify(R_x.subs(x, k * z) - response))


def check_distinct_p022_p071_norm():
    # These are separate conditional inputs: beta^2+R^2=1, unlike CLK02's
    # beta^2+((R-b)/(1-b))^2=1 for the fixed SEED root plus affine rate.
    k = s.symbols("k", positive=True)
    b = 1 - k
    z = s.symbols("z", real=True)
    h = s.sqrt(1 + (k * z) ** 2)
    f = 1 + (h - 1) / k
    beta = s.diff(f, z)
    g = f - z * beta
    R = b + k * g
    zero(beta**2 + R**2 - 1)

    # P071's scaled coordinates reproduce exactly this distinct f and response.
    x = s.symbols("x", real=True)
    h_x = s.sqrt(1 + x**2)
    y = h_x
    slope = s.diff(y, x)
    p071_response = y - x * slope
    zero(s.simplify(y.subs(x, k * z) - (1 + k * (f - 1))))
    zero(s.simplify(slope.subs(x, k * z) - beta))
    zero(s.simplify(p071_response.subs(x, k * z) - R))

    # A nonzero b changes the curvature already at order z^2; do not merge it
    # with the main trace's b-independent standard root.
    standard_root = s.sqrt(1 + z**2)
    coefficient = s.series(f - standard_root, z, 0, 4).removeO().expand().coeff(z, 2)
    zero(coefficient - (k - 1) / 2)
    zero((k - 1) / 2 + b / 2)


def check_branch_diagnostics_and_loss():
    b, z = s.symbols("b z", real=True)
    k = 1 - b
    root = s.sqrt(1 + (k * z) ** 2)
    response = 1 / root
    beta = k * z / root
    f = 1 + (root - 1) / k
    g = f - z * beta
    zero(s.simplify((response - g) / (1 - g) - b))
    zero(s.simplify(1 - beta / (z * response) - b))

    # b=0 recovers the SEED root. At rest both share diagnostics are 0/0.
    zero(s.simplify(f.subs(b, 0) - s.sqrt(1 + z**2)))
    zero(s.simplify(response.subs(b, 0) - 1 / s.sqrt(1 + z**2)))
    rest_g = s.simplify(g.subs(z, 0))
    rest_R = s.simplify(response.subs(z, 0))
    assert rest_g == rest_R == 1
    assert s.simplify((rest_R - rest_g) / (1 - rest_g)) is s.nan

    # At b=1 the norm with R=1 forces beta=0 pointwise, contradicting f''>0 on an interval.
    beta_at_endpoint = s.symbols("beta_at_endpoint", real=True)
    endpoint_norm = beta_at_endpoint**2 + 1**2 - 1
    assert s.solve(endpoint_norm, beta_at_endpoint) == [0]
    assert s.diff(s.Integer(0), z) == 0

    f_alt = 1 + s.log(s.cosh(z))
    beta_alt = s.tanh(z)
    g_alt = f_alt - z * beta_alt
    zero(s.diff(f_alt, z) - beta_alt)
    zero(f_alt.subs(z, 0) - 1)
    zero(beta_alt.subs(z, 0))
    zero(s.diff(f_alt, z, 2) - s.sech(z) ** 2)
    norm_loss = s.series(beta_alt**2 + g_alt**2 - 1, z, 0, 6).removeO()
    assert s.expand(norm_loss).coeff(z, 4) == s.Rational(1, 12)

    Rm, gm = s.symbols("R g", real=True)
    b_diag = (Rm - gm) / (1 - gm)
    zero(s.diff(b_diag, Rm) - 1 / (1 - gm))
    zero(s.diff(b_diag, gm) - (Rm - 1) / (1 - gm) ** 2)
    root_gap = 1 - 1 / s.sqrt(1 + z**2)
    assert s.limit(root_gap / z**2, z, 0) == s.Rational(1, 2)
    assert s.limit(z**2 / root_gap, z, 0) == 2


def main():
    checks = (
        check_trace_contract,
        check_homogeneous_differentials,
        check_conditional_inverse_and_source_match,
        check_distinct_p022_p071_norm,
        check_branch_diagnostics_and_loss,
    )
    for check in checks:
        check()
        print(f"PASS {check.__name__}")
    print("PASS B05 clock trace: source conditions retained, exact identities, distinct P022/P071 model, branches, negative control, and conditioning")


if __name__ == "__main__":
    main()
