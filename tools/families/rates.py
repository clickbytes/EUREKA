"""Hand-written response and rate transformations for the frozen B04 batch."""

import sympy as s


def _legendre_dual():
    z = s.symbols("z", real=True)
    beta = s.symbols("beta", real=True)
    g = 1 - beta**2 / 2
    f = 1 + z**2 / 2
    return f, {
        "stationary_value": s.expand(f - (beta * z + g).subs(beta, z)),
        "dual_slope": s.diff(f, z) - z,
    }


def _share_ambiguity():
    beta = s.symbols("beta", real=True)
    b, kappa = s.symbols("b kappa", real=True)
    R = 1 - kappa * beta**2 / 2
    Rp = s.diff(R, beta)
    Rpp = s.diff(R, beta, 2)
    g_b = (R - b) / (1 - b)
    z_b = -Rp / (1 - b)
    f_b = g_b + beta * z_b
    fpp = (1 - b) / kappa
    out = s.Tuple(g_b, z_b, f_b, fpp)
    return out, {
        "affine_response": b + (1 - b) * g_b - R,
        "legendre_value": f_b - (g_b + beta * z_b),
        "curvature_inverse": fpp + (1 - b) / Rpp,
    }


def _covered_energy():
    beta = s.symbols("beta", real=True)
    b, kappa = s.symbols("b kappa", real=True)
    R = 1 - kappa * beta**2 / 2
    Rp = s.diff(R, beta)
    z_b = -Rp / (1 - b)
    f_b = (R - b - beta * Rp) / (1 - b)
    expected = 1 + kappa * beta**2 / (2 * (1 - b))
    return s.Tuple(z_b, f_b), {
        "covered_energy": f_b - expected,
        "covered_slope": z_b - kappa * beta / (1 - b),
    }


def _observed_norm():
    z = s.symbols("z", real=True)
    b = s.symbols("b", real=True)
    root = s.sqrt(1 + (1 - b) ** 2 * z**2)
    f = 1 + (root - 1) / (1 - b)
    beta = s.diff(f, z)
    R = s.simplify(b + (1 - b) * (f - z * beta))
    return s.Tuple(f, beta, R), {
        "rest_normalization": f.subs(z, 0) - 1,
        "conditional_rate_norm": s.simplify(beta**2 + R**2 - 1),
    }


def _species_gauge():
    g = s.symbols("g", real=True)
    b1, b2, scale = s.symbols("b1 b2 scale", real=True)
    g_scaled = 1 + scale * (g - 1)
    b1_scaled = 1 - (1 - b1) / scale
    b2_scaled = 1 - (1 - b2) / scale
    r1 = b1 + (1 - b1) * g
    r2 = b2 + (1 - b2) * g
    r1_scaled = b1_scaled + (1 - b1_scaled) * g_scaled
    r2_scaled = b2_scaled + (1 - b2_scaled) * g_scaled
    return s.Tuple(g_scaled, b1_scaled, b2_scaled), {
        "species_1_rate": s.simplify(r1_scaled - r1),
        "species_2_rate": s.simplify(r2_scaled - r2),
    }


def _origin_curvature():
    b, kappa = s.symbols("b kappa", real=True)
    fpp = (1 - b) / kappa
    return fpp, {"curvature_relation": s.simplify(-kappa + (1 - b) / fpp)}


def _secant_bound():
    beta1, beta2 = s.symbols("beta1 beta2", real=True)
    g1 = 1 - beta1**2 / 2
    g2 = 1 - beta2**2 / 2
    z1, z2 = beta1, beta2
    secant = -(g2 - g1) / (beta2 - beta1)
    fixture_secant = secant.subs({beta1: 0, beta2: 1})
    return fixture_secant, {
        "quadratic_dual_secant": s.simplify(fixture_secant - s.Rational(1, 2)),
    }


def _one_point_anchor():
    g_root = 1 / s.sqrt(2)
    g_logcosh = 1 + s.log(s.cosh(1)) - s.tanh(1)
    b_logcosh = (g_root - g_logcosh) / (1 - g_logcosh)
    return s.Tuple(b_logcosh, g_logcosh, g_root), {
        "matched_anchor": s.simplify(
            b_logcosh + (1 - b_logcosh) * g_logcosh - g_root
        ),
    }


def _calibration_bound():
    e, h, M, z_min, eps_z, S = s.symbols(
        "e h M z_min eps_z S", real=True
    )
    eps_s = e / h + M * h**2 / 6
    bound = eps_s / (z_min - eps_z) + S * eps_z / (
        z_min * (z_min - eps_z)
    )
    return bound, {
        "central_difference_budget": s.simplify(
            eps_s - (e / h + M * h**2 / 6)
        ),
        "propagated_bound_form": s.simplify(
            bound
            - (
                (e / h + M * h**2 / 6) / (z_min - eps_z)
                + S * eps_z / (z_min * (z_min - eps_z))
            )
        ),
    }


def _noisy_box_projection():
    h0, h1 = s.symbols("h0 h1", real=True)
    z0, z1, z2, k = s.symbols("z0 z1 z2 k", real=True)
    lower0, upper0, lower2, upper2 = s.symbols(
        "lower0 upper0 lower2 upper2", real=True
    )
    L = h0 * z0 + h1 * z1
    U = h0 * z1 + h1 * z2
    lower_margin = upper0 - lower2 - k * L
    upper_margin = k * U - (lower0 - upper2)
    return s.Tuple(L, U, lower_margin, upper_margin), {
        "total_width": s.expand(U - L - h0*(z1-z0) - h1*(z2-z1)),
        "box_width": s.expand(lower_margin + upper_margin - k*(U-L) - (upper0-lower0) - (upper2-lower2)),
    }


RECIPES = [
    {
        "key": "rates.legendre_dual",
        "inputs": ["P046/F01", "P067/F01"],
        "operation": "dual",
        "units": "Dimensionless f, g, beta, and z; no dimensional energy is reconstructed.",
        "domain": "Strict dual slope on the quadratic fixture g(beta)=1-beta^2/2; beta and z are real.",
        "fixed": "The normalized rest value g(0)=1 and the fixture curvature g''=-1 are fixed.",
        "boundary": "The fixture is a local algebraic control; it supplies no observed endpoint data.",
        "claim": "The hand-dual of the stated quadratic concave g is f(z)=1+z^2/2.",
        "limits": "This single fixture does not establish a general dispersion law or clock interpretation.",
        "compute": _legendre_dual,
    },
    {
        "key": "rates.share_ambiguity",
        "inputs": ["P067/F01", "P046/F01"],
        "operation": "invert",
        "units": "Dimensionless response R, dual slope beta, momentum coordinate z, and energy f.",
        "domain": "R(beta)=1-kappa*beta^2/2, kappa>0, 0<=b<1, on a covered invertible interval.",
        "fixed": "The rest normalization R(0)=1 and one constant share b are fixed.",
        "boundary": "Only points on the declared dual interval are reconstructed; no extrapolation is implied.",
        "claim": "The affine response admits g_b=(R-b)/(1-b), z_b=-R'/(1-b), and f_b=g_b+beta*z_b.",
        "limits": "The quadratic control demonstrates the ambiguity family but does not choose b or a physical f.",
        "compute": _share_ambiguity,
    },
    {
        "key": "rates.covered_energy",
        "inputs": ["P067/F04", "P067/F01"],
        "operation": "invert",
        "units": "Dimensionless energy f, beta, response R, and normalized momentum z.",
        "domain": "R(beta)=1-kappa*beta^2/2, kappa>0, 0<=b<1, only on the calibrated invertible slope interval.",
        "fixed": "The response curve and constant share b are fixed on the covered interval.",
        "boundary": "The output is the energy along covered beta values, not an extrapolation outside them.",
        "claim": "f_b(z_b(beta))=[R-b-beta*R']/(1-b) and z_b=-R'/(1-b).",
        "limits": "The identity is conditional on the response model and does not infer a rate law from data.",
        "compute": _covered_energy,
    },
    {
        "key": "rates.observed_norm",
        "inputs": ["P022/F03", "P067/F01"],
        "operation": "normalize",
        "units": "Dimensionless f, z, beta, observed response R, and share b.",
        "domain": "Positive square-root branch, real z, and 0<=b<1; common rest normalization.",
        "fixed": "The share b and the conditional observed-rate norm are fixed.",
        "boundary": "At z=0 the selected branch is f=1, beta=0, and R=1.",
        "claim": "The stipulated norm yields f=1+(sqrt(1+(1-b)^2*z^2)-1)/(1-b).",
        "limits": "This is a conditional transformation of the postulated norm, not a derivation of the norm.",
        "compute": _observed_norm,
    },
    {
        "key": "rates.species_gauge",
        "inputs": ["P067/F05", "P022/F03"],
        "operation": "map",
        "units": "Dimensionless g, species shares b_i, and positive gauge scale s.",
        "domain": "s>0; every transformed share b_i,s=1-(1-b_i)/s must remain in [0,1).",
        "fixed": "Each species retains the same affine rate R_i=b_i+(1-b_i)*g.",
        "boundary": "Only scales preserving all declared share and curvature constraints are admissible.",
        "claim": "The gauge g_s=1+s*(g-1), 1-b_i,s=(1-b_i)/s preserves each species rate.",
        "limits": "Rate preservation alone leaves the absolute share scale undetermined.",
        "compute": _species_gauge,
    },
    {
        "key": "rates.origin_curvature",
        "inputs": ["P046/F03", "P067/F01"],
        "operation": "invert",
        "units": "Dimensionless origin curvature of response and energy functions.",
        "domain": "0<=b<1 and finite nonzero f''(0); the dual calibration is at the origin.",
        "fixed": "The affine response share b and common origin calibration are fixed.",
        "boundary": "Only the origin curvature is inferred, not the full response curve.",
        "claim": "The curvature relation R''(0)=-(1-b)/f''(0) inverts to f''(0)=-(1-b)/R''(0).",
        "limits": "The inverse is singular when R''(0)=0 and is conditional on the stated affine dual model.",
        "compute": _origin_curvature,
    },
    {
        "key": "rates.secant_bound",
        "inputs": ["P046/F05", "P046/F01"],
        "operation": "bound",
        "units": "Dimensionless dual slope and momentum coordinates.",
        "domain": "beta1<beta2 on one concave dual curve whose z=-g' is strictly increasing.",
        "fixed": "The dual curve and both endpoint values are fixed.",
        "boundary": "The strict secant interior applies to a nondegenerate interval; endpoint equality is a limiting case.",
        "claim": "z1<-(g2-g1)/(beta2-beta1)<z2 for strictly increasing z on the interval.",
        "limits": "The quadratic fixture checks one secant value; endpoint ordering remains an analytical premise.",
        "compute": _secant_bound,
    },
    {
        "key": "rates.one_point_anchor",
        "inputs": ["P067/F02", "P001/F02", "P001/F03"],
        "operation": "substitute",
        "units": "Dimensionless responses and share at z=1.",
        "domain": "Root and log-cosh development controls at z=1; 1-g_logcosh(1) must be nonzero.",
        "fixed": "The target response is the root control g_root(1)=1/sqrt(2).",
        "boundary": "This one-point anchor matches only that response value and makes no curve-wide identification.",
        "claim": "b_L=(g_root(1)-g_logcosh(1))/(1-g_logcosh(1)) matches the affine response at this point.",
        "limits": "The fitted control share is post hoc and is not an empirical estimate or a blind prediction.",
        "compute": _one_point_anchor,
    },
    {
        "key": "rates.calibration_bound",
        "inputs": ["P067/F03", "P046/F03"],
        "operation": "bound",
        "units": "Dimensionless response slope, normalized momentum, and error bounds.",
        "domain": "z_min>eps_z>=0, h>0, and |R'|<=S on the calibration cell; endpoint response errors <=e and |R'''|<=M.",
        "fixed": "The true response and the stated endpoint, curvature, and momentum error bounds are fixed.",
        "boundary": "The denominator margin z_min-eps_z must be positive; no bound is supplied at or across zero momentum.",
        "claim": "The share error is bounded by eps_s/(z_min-eps_z)+S*eps_z/[z_min*(z_min-eps_z)], eps_s=e/h+M*h^2/6.",
        "limits": "This propagates declared deterministic bounds and supplies no calibration data or probabilistic coverage.",
        "compute": _calibration_bound,
    },
    {
        "key": "rates.noisy_box_projection",
        "inputs": ["P072/F03", "P067/F03"],
        "operation": "bound",
        "units": "Dimensionless beta, z, rate-box endpoints, and scale k.",
        "domain": "Positive cell widths, 0<k<=1, strictly increasing momentum nodes, and one shared rate value per node.",
        "fixed": "The two-cell endpoints and exact momentum grid are fixed; rate values may vary inside their boxes.",
        "boundary": "Both strict margin certificates must be positive for this contiguous block; all contiguous blocks are required globally.",
        "claim": "For a block, feasibility requires u_i-l_j>k*L_ij and l_i-u_j<k*U_ij, with endpoint-weighted moments L and U.",
        "limits": "This recipe returns one symbolic two-cell block; it does not certify every block of an arbitrary grid.",
        "compute": _noisy_box_projection,
    },
]
