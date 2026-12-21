"""Small, explicit symbolic trace for the cross-project clock example."""

import sympy as s


def _zero_checks(checks):
    out = {}
    for name, value in checks.items():
        reduced = s.simplify(s.together(value))
        if reduced != 0:
            raise AssertionError(f"{name} did not reduce to zero: {reduced}")
        out[name] = "0"
    return out


def trace():
    """Return five JSON-safe, hand-catalogued derivation records."""
    U, c = s.symbols("U c", positive=True)
    p = s.symbols("p", real=True)
    z = p * c / U
    z_symbol = s.symbols("z", real=True)
    f_root_symbol = s.sqrt(1 + z_symbol**2)
    beta_symbol = s.diff(f_root_symbol, z_symbol)
    f_root = f_root_symbol.subs(z_symbol, z)
    H = U * f_root
    E = s.sqrt(U**2 + (p * c) ** 2)
    beta_root = beta_symbol.subs(z_symbol, z)
    g_root = s.simplify((f_root_symbol - z_symbol * beta_symbol).subs(z_symbol, z))
    v = c**2 * p / E
    gamma = E / U
    root_residuals = _zero_checks(
        {
            "root_energy": H - E,
            "Hamiltonian_velocity": s.diff(H, p) - v,
            "fixed_momentum_U_derivative": s.diff(H, U) - 1 / gamma,
            "root_response_is_inverse_gamma": g_root - 1 / gamma,
            "beta_is_v_over_c": beta_root - v / c,
        }
    )

    beta = s.symbols("beta", real=True)
    b = s.symbols("b", real=True)
    k = 1 - b
    g_pos = s.sqrt(1 - beta**2)
    R = b + k * g_pos
    substitution_residuals = _zero_checks(
        {
            "root_rate_norm": beta**2 + g_pos**2 - 1,
            "affine_share": R - (b + (1 - b) * g_pos),
            "inverse_root_rate_norm": beta**2 + ((R - b) / k) ** 2 - 1,
        }
    )

    b_from_g = (R - g_pos) / (1 - g_pos)
    b_from_beta = (R - s.sqrt(1 - beta**2)) / (
        1 - s.sqrt(1 - beta**2)
    )
    inverse_residuals = _zero_checks(
        {
            "share_from_base_response": b_from_g - b,
            "share_from_positive_root": b_from_beta - b,
            "complementary_share": k + b - 1,
        }
    )

    b_edge = s.symbols("b", real=True)
    R_edge = b_edge + (1 - b_edge) * g_pos
    b_response = (R_edge - g_pos) / (1 - g_pos)
    edge_residuals = _zero_checks(
        {
            "rest_rate_all_shares": R_edge.subs(beta, 0) - 1,
            "rest_base_response": g_pos.subs(beta, 0) - 1,
            "b_one_rate": R_edge.subs(b_edge, 1) - 1,
            "b_zero_rate_equals_base": R_edge.subs(b_edge, 0) - g_pos,
            "nonrest_b_one_diagnostic": b_response.subs(b_edge, 1) - 1,
        }
    )

    z_alt = s.symbols("z", real=True)
    f_alt = 1 + s.log(s.cosh(z_alt))
    beta_alt = s.tanh(z_alt)
    g_alt = f_alt - z_alt * beta_alt
    norm_loss = s.series(beta_alt**2 + g_alt**2 - 1, z_alt, 0, 6).removeO()
    quartic_loss = s.expand(norm_loss).coeff(z_alt, 4)
    if quartic_loss != s.Rational(1, 12):
        raise AssertionError(f"unexpected log-cosh norm-loss coefficient: {quartic_loss}")
    R_meas, g_meas = s.symbols("R g", real=True)
    b_diagnostic = (R_meas - g_meas) / (1 - g_meas)
    sensitivity_R = s.diff(b_diagnostic, R_meas)
    sensitivity_g = s.diff(b_diagnostic, g_meas)
    alternative_residuals = _zero_checks(
        {
            "alternative_slope": s.diff(f_alt, z_alt) - beta_alt,
            "alternative_matched_response": f_alt - z_alt * beta_alt - g_alt,
            "alternative_rest_energy": f_alt.subs(z_alt, 0) - 1,
            "alternative_rest_slope": beta_alt.subs(z_alt, 0),
            "quartic_norm_loss_coefficient": quartic_loss - s.Rational(1, 12),
            "rate_sensitivity": sensitivity_R - 1 / (1 - g_meas),
            "response_sensitivity": sensitivity_g
            - (R_meas - 1) / (1 - g_meas) ** 2,
        }
    )

    return [
        {
            "id": "CLK01",
            "operation": "OP05",
            "expression": "H=U*sqrt(1+z^2)=sqrt(U^2+(pc)^2); beta=z/sqrt(1+z^2); g=1/sqrt(1+z^2)=1/gamma; dH=v dp+(1/gamma)dU",
            "conditions": [
                "U>0, c>0, z=pc/U, beta is the dimensionless Hamiltonian velocity v/c.",
                "The root dispersion follows only after SEED's stated norm premise; the identity matches STO's dE differential on that branch.",
            ],
            "parents": ["SEED.H", "STO.E"],
            "hypothetical": True,
            "residuals": root_residuals,
        },
        {
            "id": "CLK02",
            "operation": "OP02",
            "expression": "Substitute the SEED root g=+sqrt(1-beta^2) into TM's affine share: R=b+(1-b)g. Thus beta^2+((R-b)/(1-b))^2=1 for b<1.",
            "conditions": [
                "The positive root is selected continuously from g(0)=1; finite root momentum has |beta|<1.",
                "TM D1-068 has the general form R=b+aD; this trace adds the calibrated line a+b=1 and identifies the native D with Hamiltonian g. Both are extra cross-model premises, not results of D1-068.",
                "This is the root-plus-share relation. It is not P022/F03's separate postulate beta^2+R^2=1.",
            ],
            "parents": ["CLK01", "TM.R", "SEED.H"],
            "hypothetical": True,
            "residuals": substitution_residuals,
        },
        {
            "id": "CLK03",
            "operation": "OP09",
            "expression": "For beta!=0, b=(R-g)/(1-g)=(R-sqrt(1-beta^2))/(1-sqrt(1-beta^2)); the diagnostic requires the positive root and an independent base response or beta calibration.",
            "conditions": [
                "This diagnostic retains the additional calibrated line a+b=1 inside TM's general R=b+aD form; 0<=b<=1 is allowed and the displayed denominator is nonzero only away from beta=0.",
                "No inverse of an arbitrary registry string is performed; this is a hand-derived rational rearrangement of the stated affine relation.",
            ],
            "parents": ["CLK02", "TM.R"],
            "hypothetical": True,
            "residuals": inverse_residuals,
        },
        {
            "id": "CLK04",
            "operation": "OP09",
            "expression": "At beta=0, g=R=1 for every b, so the diagnostic is 0/0. At b=1, R=1 independently of g; away from rest the calibrated formula returns b=1. At b=0, R=g=sqrt(1-beta^2), the SEED root rate.",
            "conditions": [
                "The affine response extends to b=1, although the normalized expression in CLK02 divides by 1-b and is then undefined.",
                "At rest no rate-only measurement identifies b. A nonzero beta plus the calibrated base response distinguishes the share under this model.",
                "This b=1 degeneracy is not P022/F03's b=1 incompatibility: P022 imposes a different norm on R.",
            ],
            "parents": ["CLK03", "TM.R"],
            "hypothetical": True,
            "residuals": edge_residuals,
        },
        {
            "id": "CLK05",
            "operation": "OP07",
            "expression": "f_alt=1+ln(cosh(z)) has beta=tanh(z), g=f_alt-z*beta and beta^2+g^2-1=z^4/12+O(z^6), so it loses the SEED root norm despite matching the rest values. For b=(R-g)/(1-g), db/dR=1/(1-g), db/dg=(R-1)/(1-g)^2; near rest of the root branch 1-g~beta^2/2, so the rate diagnostic is ill-conditioned as beta->0.",
            "conditions": [
                "The log-cosh function from P001/F03 is a mathematical negative control: f_alt(0)=1, beta(0)=0, f_alt''=sech(z)^2>0 and beta tends to 1 on the positive half-line.",
                "P022/F03 and P071/F03 are checked separately in the B05 control; they impose beta^2+R^2=1 and yield a different scaled-root f. They are not parents of this root-plus-share chain.",
                "The conditioning statement is local to the stipulated share inversion and is not an uncertainty or empirical performance claim.",
            ],
            "parents": ["CLK03"],
            "hypothetical": True,
            "residuals": alternative_residuals,
        },
    ]
