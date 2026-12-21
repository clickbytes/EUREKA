"""Hand-translated, bounded energy recipes for the B04 engineering study.

These are local symbolic maps of named records, not registry interpretation or
physical validation. Energies and q=pc are measured in joules unless stated.
"""

import sympy as s


# P070 common energy variables: U, M, q, and Q are positive energies; c is
# positive speed. beta is a dimensionless speed in (0, 1), gamma its factor.
U, M, Q = s.symbols("U M Q", positive=True)
q = s.symbols("q", real=True)
c = s.symbols("c", positive=True)
beta = s.symbols("beta", positive=True)
gamma = 1 / s.sqrt(1 - beta**2)
lam = s.symbols("lambda", positive=True)
kH, kA = s.symbols("k_H k_A", positive=True)
lamH, lamA = 1 / kH, kA
F = lambda m, x=q: s.sqrt(m**2 + x**2)
H = lambda u, m, x=q: u - m + F(m, x)


# P044 affine share variables. d is the positive internal-energy gap and b
# is the direct share; m and q are the initial rest-energy and momentum-energy.
b, d, m = s.symbols("b d m", real=True)
mp = m + (1 - b) * d
Em = lambda mass: s.sqrt(mass**2 + q**2)


# P061 variables use SI mass m61, momentum p61 and speed c61.  The squared
# rest-energy coordinate avoids silently changing mass units into energy units.
m61, ma, mb, p61 = s.symbols("m_61 m_a m_b p", positive=True)
c61 = s.symbols("c_61", positive=True)
r61 = p61 / c61
E61 = lambda mass: c61**2 * s.sqrt(mass**2 + r61**2)


def _recipe(key, inputs, operation, units, domain, fixed, boundary, claim,
            limits, compute):
    return {
        "key": key,
        "inputs": inputs,
        "operation": operation,
        "units": units,
        "domain": domain,
        "fixed": fixed,
        "boundary": boundary,
        "claim": claim,
        "limits": limits,
        "compute": compute,
    }


def _kinetic_law():
    result = H(U, M)
    # A common rest increment d in U and M cancels the affine bookkeeping
    # terms. The remaining finite kinetic increment is exactly P044/F01 at
    # pure mass share b=0, with endpoint energies F(M) and F(M+d).
    d0 = s.symbols("d_0", positive=True)
    h0 = H(U, M)
    h1 = H(U + d0, M + d0)
    p044_pure_mass_secant = (2 * M + d0) / (F(M + d0) + F(M))
    return result, {
        "common_rest_increment": (h1 - h0) / d0 - p044_pure_mass_secant,
        "rest_energy_coordinate_slope": s.diff(result, U) - 1,
    }


def _velocity_derivative():
    energy = H(U, M)
    v_over_c = q / s.sqrt(M**2 + q**2)
    return v_over_c, {
        "velocity_from_energy": s.diff(energy, q) - v_over_c,
        "rest_slope": s.diff(v_over_c, q).subs(q, 0) - 1 / M,
    }


def _matched_inertia_bound():
    defect = lamH - 1 + 1 - lamA
    result = s.Tuple(lamH, lamA, defect)
    return result, {
        "heavy_ratio_certificate": lamH - (1 + (1 - kH) / kH),
        "affine_ratio_certificate": lamA - (1 - (1 - kA)),
        "zero_defect_certificate": defect - ((1 - kH) / kH + (1 - kA)),
    }


def _receiver_transfer():
    mnew = M + lam * Q
    fixed_p = (1 - lam) * Q + F(mnew) - F(M)
    fixed_v = Q * (1 + lam * (gamma - 1))
    delta_q = gamma * beta * lam * Q
    rationalized = (1 - lam) * Q + lam * Q * (mnew + M) / (F(mnew) + F(M))
    result = s.Tuple(fixed_p, fixed_v, delta_q)
    return result, {
        "fixed_p_rationalization": fixed_p - rationalized,
        # On the positive branch the two endpoint kinetic energies are
        # gamma*M and gamma*(M+lambda*Q), respectively.
        "fixed_v_energy_difference": fixed_v
        - (Q - lam * Q + gamma * lam * Q),
        "positive_branch_energy_shell": (gamma * M) ** 2
        - M**2 - (gamma * beta * M) ** 2,
        "momentum_transfer": delta_q - (gamma * beta * lam * Q),
        "full_inertia_receiver_limit": fixed_p.subs(lam, 1)
        - Q * (2 * M + Q) / (F(M + Q) + F(M)),
    }


def _momentum_detector_inverse():
    delta_p = gamma * beta * lam * Q / c
    X = c**2 * delta_p / (gamma * (beta * c))
    inferred_share = X / Q
    result = s.Tuple(X, inferred_share)
    return result, {
        "detector_product": X - lam * Q,
        "inverse_recovery": inferred_share - lam,
    }


def _receiver_specialization():
    # P018/F03 is the lambda=1, fixed-p receiver increment of P070/F04.
    delta_p = Q * (2 * M + Q) / (F(M + Q) + F(M))
    delta_v = gamma * Q
    result = s.Tuple(delta_p, delta_v)
    return result, {
        "fixed_p_direct_difference": delta_p - (F(M + Q) - F(M)),
        "P070_full_inertia_limit": delta_p - _receiver_transfer()[0][0].subs(lam, 1),
        "fixed_v_response": delta_v - gamma * Q,
    }


def _affine_fixed_p_response():
    q0 = s.symbols("q_0", real=True)
    e0 = s.sqrt(m**2 + q0**2)
    e1 = s.sqrt(mp**2 + q0**2)
    response = b + (1 - b) * (mp + m) / (e1 + e0)
    direct_gap = b * d + e1 - e0
    result = response
    return result, {
        "secant_response": direct_gap / d - response,
        "fixed_momentum_energy": e1 - e0 - (mp**2 - m**2) / (e1 + e0),
    }


def _affine_matched_speed_phase():
    be = s.symbols("beta_44", positive=True)
    ga = 1 / s.sqrt(1 - be**2)
    dq = ga * be * (1 - b) * d
    delta_h = b * d + ga * (1 - b) * d
    delta_action_rate = (delta_h - be * dq) / d
    stated = b + (1 - b) / ga
    return delta_action_rate, {
        "matched_speed_phase": delta_action_rate - stated,
        "lorentz_identity": ga**2 * (1 - be**2) - 1,
    }


def _fixed_p_mass_gap():
    delta = E61(mb) - E61(ma)
    rationalized = c61**2 * (mb**2 - ma**2) / (
        s.sqrt(mb**2 + r61**2) + s.sqrt(ma**2 + r61**2)
    )
    result = delta
    return result, {
        "fixed_p_secant": delta - rationalized,
        "P044_pure_mass_secant": delta / (mb - ma)
        - c61**2 * (mb + ma) / (s.sqrt(mb**2 + r61**2) + s.sqrt(ma**2 + r61**2)),
    }


def _mass_derivative_curvature_bound():
    energy = E61(m61)
    first = c61**2 * m61 / s.sqrt(m61**2 + r61**2)
    second = c61**2 * r61**2 / (m61**2 + r61**2) ** s.Rational(3, 2)
    dm = mb - ma
    curvature_sup = c61**2 * r61**2 / (ma**2 + r61**2) ** s.Rational(3, 2)
    remainder_bound = curvature_sup * dm**2 / 8
    result = s.Tuple(first, second, remainder_bound)
    return result, {
        "mass_first_derivative": s.diff(energy, m61) - first,
        "mass_curvature": s.diff(first, m61) - second,
        "curvature_slope": s.diff(second, m61)
        + 3 * c61**2 * r61**2 * m61 / (m61**2 + r61**2) ** s.Rational(5, 2),
        "fixed_p_finite_gap": E61(mb) - E61(ma)
        - c61**2 * (mb**2 - ma**2)
        / (s.sqrt(mb**2 + r61**2) + s.sqrt(ma**2 + r61**2)),
    }


RECIPES = [
    _recipe(
        "energy.kinetic_law", ["P070/F01", "P044/F01"], "map",
        "U, M, q, H in J; q=pc; c in m/s", "M>0, real q, calibrated common momentum",
        "q fixed in the displayed state law", "One receiver in one inertial lab; one energy reference",
        "H=U-M+sqrt(M^2+q^2) is the P070 homogeneous kinetic law.",
        "The map does not identify U with M or derive a source dynamics.", _kinetic_law),
    _recipe(
        "energy.velocity_derivative", ["P070/F02", "P070/F01"], "differentiate",
        "v/c dimensionless; q and M in J", "M>0, real q; positive-energy branch",
        "U and M fixed while differentiating q", "Same lab frame and momentum coordinate as energy.kinetic_law",
        "dH/dq=q/sqrt(M^2+q^2)=v/c; the rest slope is 1/M.",
        "Only this calibrated Hamiltonian derivative is represented.", _velocity_derivative),
    _recipe(
        "energy.matched_initial_inertia", ["P070/F03", "P070/F02"], "bound",
        "lambda_H, lambda_A dimensionless", "0<k_H<=1 and 0<k_A<=1",
        "Initial calibrated inertia and common rest increment", "Two-state comparison at aligned rest reference",
        "The mismatch defect is (1-k_H)/k_H+(1-k_A); it vanishes iff both k values are one.",
        "The inequalities use the stated coefficient domain; this is an algebraic model result.", _matched_inertia_bound),
    _recipe(
        "energy.receiver_transfer", ["P070/F04", "P070/F03", "P018/F03"], "map",
        "U, M, Q, q in J; c*Delta-p in J", "M,Q>0; lambda>0; 0<beta<1; M+lambda Q>0",
        "Fixed-p branch holds q; fixed-v branch holds beta and updates q=gamma*beta*M",
        "Receiver alone; fixed-p and fixed-v are separate transfer protocols",
        "Delta-H_p=(1-lambda)Q+F(M+lambda Q)-F(M); Delta-H_v=Q[1+lambda(gamma-1)]; c Delta-p=gamma beta lambda Q.",
        "Conditional on the transfer ledger; radiation-only feasibility needs Delta-H>=c|Delta-p|.", _receiver_transfer),
    _recipe(
        "energy.momentum_detector_inverse", ["P070/F05", "P070/F04"], "invert",
        "X and Q in J; inferred lambda dimensionless", "Q>0 and known nonzero speed 0<beta<1",
        "Known gamma and speed; X=c^2 Delta-p/(gamma v)", "Single receiver, calibrated lab and transfer ledger",
        "For exact inputs X=lambda Q, so lambda=X/Q.",
        "Noise discrimination needs the P070/F05 error assumptions; this recipe checks the exact inverse only.", _momentum_detector_inverse),
    _recipe(
        "energy.receiver_specialization", ["P018/F03", "P070/F04"], "normalize",
        "Delta-E and Q in J; gamma dimensionless", "M,Q>0; fixed p or fixed speed as named",
        "Fixed-p expression uses q; fixed-v expression uses beta", "Equilibrium receiver and retained gain Q",
        "The fixed-p response is the lambda=1 P070 receiver increment; at fixed speed Delta-E_v=gamma Q.",
        "No detector, open-system boundary, or empirical heating law is represented.", _receiver_specialization),
    _recipe(
        "energy.affine_fixed_p_response", ["P044/F01", "P070/F04"], "normalize",
        "Response dimensionless; m,q,d in J", "d>0, m>0, 0<=b<=1, m+(1-b)d>0, real q",
        "q fixed; m'=m+(1-b)d", "One affine-share carrier with positive endpoint energies",
        "Delta-H/d=b+(1-b)(m'+m)/(E'+E) at fixed momentum.",
        "A finite secant, not a local derivative; the affine coupling is stipulated.", _affine_fixed_p_response),
    _recipe(
        "energy.affine_matched_speed_phase", ["P044/F02", "P044/F01"], "normalize",
        "Phase-energy response dimensionless; d in J", "d>0, 0<=b<=1, 0<beta<1",
        "Common coordinate speed beta c; mass-energy component changes by (1-b)d",
        "Specified coherent path and shared phase reference event",
        "Delta(H-pv)/d=b+(1-b)/gamma.",
        "Conditional plane-wave phase model; it does not identify an arbitrary process clock.", _affine_matched_speed_phase),
    _recipe(
        "energy.fixed_p_mass_gap", ["P061/F02", "P044/F01"], "normalize",
        "Delta-E in J; p in kg m/s; m in kg; c in m/s", "c>0, m_a,m_b>0, real p",
        "Lab momentum p fixed across the positive-mass endpoints", "One inertial frame and the P061 plane-wave Hamiltonian",
        "Delta-E=c^2[sqrt(m_b^2+(p/c)^2)-sqrt(m_a^2+(p/c)^2)].",
        "A fixed-p energy difference; no common-velocity worldline is asserted.", _fixed_p_mass_gap),
    _recipe(
        "energy.mass_derivative_curvature", ["P061/F03", "P061/F02"], "bound",
        "E_m in J/kg; E_mm in J/kg^2; bound in J", "c>0, p real, 0<m_a<=m_b",
        "p fixed; midpoint remainder uses the interval [m_a,m_b]", "Positive relativistic Hamiltonian in one lab frame",
        "E_m=c^2 m/sqrt(m^2+(p/c)^2), E_mm>=0; the midpoint error is bounded by the maximum curvature times (m_b-m_a)^2/8.",
        "Taylor's midpoint remainder theorem is analytical; curvature maximum at m_a follows from m_a>0 and monotone decrease.", _mass_derivative_curvature_bound),
]
