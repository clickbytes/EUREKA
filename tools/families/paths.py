"""Hand-translated phase-family recipes for the frozen B04 batch."""

import sympy as s


def _p053_f01():
    e0, p0 = s.Integer(10), s.Integer(0)
    ef, pf = s.Integer(7), s.Integer(1)
    ea, pa = s.Integer(9), s.Integer(-1)
    eb, pb = s.Integer(8), s.Integer(2)
    m2a = ea**2 - pa**2
    m2b = eb**2 - pb**2
    return s.Tuple(m2a, m2b), {
        "same_initial_energy_a": e0 - (ea + 1),
        "same_initial_momentum_a": p0 - (pa + 1),
        "same_initial_energy_b": e0 - (eb + 2),
        "same_initial_momentum_b": p0 - (pb - 2),
        "same_final_energy_a": ea - 2 - ef,
        "same_final_momentum_a": pa + 2 - pf,
        "same_final_energy_b": eb - 1 - ef,
        "same_final_momentum_b": pb - 1 - pf,
    }


def _p053_f02():
    ea, pa = s.Integer(9), s.Integer(-1)
    eb, pb = s.Integer(8), s.Integer(2)
    ra = (ea**2 - pa**2) / ea
    rb = (eb**2 - pb**2) / eb
    return s.Tuple(ra, rb), {
        "branch_a_rate": ra - s.Rational(80, 9),
        "branch_b_rate": rb - s.Rational(15, 2),
    }


def _p057_f03():
    ea, pa = s.Integer(9), s.Integer(-1)
    eb, pb = s.Integer(8), s.Integer(2)
    ga = ea - pa**2 / ea
    gb = eb - pb**2 / eb
    return s.Tuple(ga, gb), {
        "branch_a_equals_mass_rate": ga - (ea**2 - pa**2) / ea,
        "branch_b_equals_mass_rate": gb - (eb**2 - pb**2) / eb,
        "branch_a_source_rate": ga - s.Rational(80, 9),
        "branch_b_source_rate": gb - s.Rational(15, 2),
    }


def _p057_f04():
    beta = s.symbols("beta", real=True)
    ma, mb, c = s.symbols("m_a m_b c", positive=True)
    dm = ma - mb
    v = beta * c
    gamma = 1 / s.sqrt(1 - beta**2)
    delta_e = gamma * dm * c**2
    delta_p = gamma * dm * v
    energy_minus_work = delta_e - v * delta_p
    mass_rate = dm * c**2 / gamma
    proper_time_rate = dm * c**2 * s.sqrt(1 - beta**2)
    return s.Tuple(energy_minus_work, mass_rate, proper_time_rate), {
        "common_velocity_energy_relation": s.simplify(energy_minus_work - mass_rate),
        "proper_time_relation": s.simplify(mass_rate - proper_time_rate),
    }


def _p066_f01():
    ea, pa = s.Integer(9), s.Integer(-1)
    eb, pb = s.Integer(8), s.Integer(2)
    sa = pa**2 / ea - ea
    sb = pb**2 / eb - eb
    return s.Tuple(sa, sb), {
        "branch_a_opposite_recoil_integrand": sa + (ea - pa**2 / ea),
        "branch_b_opposite_recoil_integrand": sb + (eb - pb**2 / eb),
        "branch_a_value": sa + s.Rational(80, 9),
        "branch_b_value": sb + s.Rational(15, 2),
    }


def _p066_f03():
    zeta, eta = s.symbols("zeta eta", complex=True)
    delta_s, hbar, phi_cal, chi = s.symbols(
        "DeltaS hbar phi_cal chi", real=True
    )
    phase = delta_s / hbar + phi_cal
    cfringe = zeta * eta * s.exp(s.I * phase)
    probability = (1 + s.re(s.exp(s.I * chi) * cfringe)) / 2
    return s.Tuple(cfringe, probability), {
        "dark_path": cfringe.subs(eta, 0),
        "complementary_ports": probability + probability.subs(chi, chi+s.pi) - 1,
        "quadrature_probability": 2*probability.subs(chi,s.pi/2)-1+s.im(cfringe),
    }


def _p066_f04():
    t, sigma = s.symbols("T sigma_x", positive=True)
    dx = 13 * t / 36
    spatial_overlap = s.exp(-(dx**2) / (8 * sigma**2))
    return s.Tuple(spatial_overlap, dx), {
        "coincident": spatial_overlap.subs(t, 0)-1,
        "width_response": sigma**3*s.diff(spatial_overlap,sigma)-dx**2*spatial_overlap/4,
        "witness_displacement": dx - (s.Rational(2,8)+s.Rational(1,9))*t,
    }


def _p073_f01():
    energy, a = s.symbols("E a", positive=True)
    b = 3 * a * (energy - a) / (energy + a)
    x_a = a / (energy - a)
    x_b = -a / (energy - a) + (b - a) / (energy - a - b)
    delta_i = 2 * a * (energy - 2 * a) / (energy - a)
    direct_delta_i = b - a + (b - a) ** 2 / (energy - a - b)
    final_energy = energy - 2 * a - b
    final_mass2 = final_energy**2 - b**2
    return s.Tuple(b, x_a, delta_i, final_mass2), {
        "shared_arrival": s.factor(x_a - x_b),
        "last_action_increment": s.factor(delta_i - direct_delta_i),
        "final_mass_shell_identity": s.factor(
            final_mass2 - (energy-2*a)*(energy**2-7*a*energy+4*a**2)/(energy+a)
        ),
    }


def _p073_f03():
    # A finite, exact ambiguity witness; the general disk geometry remains a
    # stated analytic premise of P073/F03.
    half_arc = s.Rational(1, 10)
    distance = s.Rational(3, 10)
    radius_sum = 2 * s.asin(s.sin(half_arc)) + 2 * s.asin(s.sin(half_arc))
    margin = distance - radius_sum
    return s.Tuple(distance, radius_sum, margin), {
        "arcsin_positive_branch": s.asin(s.sin(half_arc)) - half_arc,
        "ambiguity_witness_margin": margin - s.Rational(-1, 10),
    }


def _p073_f04():
    visibility = s.symbols("V", positive=True)
    action_gap = s.Rational(18, 5)
    adjacent_gain_gap = 5 * s.pi / 18
    wide_gain_gap = 5 * s.pi / 9
    adjacent_phase = adjacent_gain_gap * action_gap
    wide_phase = wide_gain_gap * action_gap
    adjacent_threshold = visibility * s.sin(adjacent_phase / 4)
    wide_separation = s.Integer(0)
    wide_threshold = visibility * s.sin(wide_separation / 4)
    # The wide phase is one full turn and aliases to zero separation.
    return s.Tuple(
        adjacent_phase,
        adjacent_threshold,
        wide_phase,
        s.Integer(0),
    ), {
        "adjacent_phase_is_half_turn": adjacent_phase - s.pi,
        "adjacent_threshold": s.simplify(
            adjacent_threshold - visibility / s.sqrt(2)
        ),
        "wide_phase_is_full_turn": wide_phase - 2 * s.pi,
        "wide_separation_after_alias": wide_separation,
        "wide_aliased_threshold": wide_threshold,
    }


RECIPES = [
    {
        "key": "phase.p053.f01",
        "inputs": ["P053/F01"],
        "operation": "normalize",
        "units": "c=1; invariant mass squared in energy squared",
        "domain": "Prescribed positive-energy collinear photon recoils in one lab; target states are those listed in P053/F01.",
        "fixed": "Initial target four-momentum (10,0), both listed photon four-momenta, and their order within each history.",
        "boundary": "Open target during emission; escaped photons are included only in the stated recoil bookkeeping.",
        "claim": "The two histories share initial and final target four-momenta while their intermediate invariant masses squared are 80 and 60.",
        "limits": "A finite kinematic witness only; it is not an emission law, transition model, clock reading, or visibility claim.",
        "compute": _p053_f01,
    },
    {
        "key": "phase.p053.f02",
        "inputs": ["P053/F02", "P053/F01"],
        "operation": "map",
        "units": "c=1; energy per unit lab time",
        "domain": "The two intermediate future-timelike target states (9,-1) and (8,2), under the conditional mass-phase functional.",
        "fixed": "The common intermediate lab duration and the listed intermediate four-momenta.",
        "boundary": "Target history between stipulated emission impulses; escaped radiation is outside this phase integral.",
        "claim": "Mapping M squared over E to the two intermediate states gives 80/9 and 15/2.",
        "limits": "This conditional phase-energy rate is not a measured transition rate or a universal clock law.",
        "compute": _p053_f02,
    },
    {
        "key": "phase.p057.f03",
        "inputs": ["P057/F03", "P053/F02"],
        "operation": "map",
        "units": "c=1; energy per unit lab time",
        "domain": "Future-timelike target four-momenta with E>0 and E squared greater than p squared.",
        "fixed": "The same lab frame and the two intermediate target states from the P053 witness.",
        "boundary": "Free target coasting segments only; no emission-impulse contribution is included.",
        "claim": "The recoil integrand E-p squared over E reproduces the P053 rates 80/9 and 15/2 for the two states.",
        "limits": "The identity is kinematic for the stated target; it does not extend the conditional phase model to other systems.",
        "compute": _p057_f03,
    },
    {
        "key": "phase.p057.f04",
        "inputs": ["P057/F04", "P001/F02", "P057/F03"],
        "operation": "substitute",
        "units": "Energy times time divided by hbar is dimensionless; c is retained.",
        "domain": "Two coherent diagonal branches with positive masses, a common constant velocity, |v|<c, common worldline, and a specified phase reference.",
        "fixed": "Common velocity v, elapsed coordinate time t, and common phase reference.",
        "boundary": "A closed two-branch phase comparison on one shared worldline; no open-system transition is modeled.",
        "claim": "At a common velocity, Delta E-v Delta p equals Delta m c squared divided by gamma and equals Delta m c squared times d tau/dt.",
        "limits": "The result is conditional on coherent diagonal branches and the shared worldline; it does not establish a preparation or visibility.",
        "compute": _p057_f04,
    },
    {
        "key": "phase.p066.f01",
        "inputs": ["P066/F01", "P057/F03", "P057/F04"],
        "operation": "map",
        "units": "c=1; canonical action rate in energy units",
        "domain": "Future-timelike free target segments with E>0 and xdot=p/E.",
        "fixed": "The same lab frame and the two P053 intermediate target states.",
        "boundary": "Canonical action of the open target's free segments; emission impulses and escaped photons are not part of this rate.",
        "claim": "For both connected states, the canonical action rate is the negative of the positive recoil integrand.",
        "limits": "This sign relation concerns the declared free segments and does not imply a fringe or phase visibility.",
        "compute": _p066_f01,
    },
    {
        "key": "phase.p066.f03",
        "inputs": ["P066/F03", "P057/F04", "P066/F01"],
        "operation": "map",
        "units": "Delta S/hbar, calibration phase, chi, and overlap phases are dimensionless.",
        "domain": "Balanced coherent preparation, common readout event, and explicit complex radiation and target-output overlaps.",
        "fixed": "The detector event, calibrated reference, and scan phase chi.",
        "boundary": "The target and radiation mode overlaps enter as separate factors in the stipulated readout model.",
        "claim": "The complex fringe coefficient is zeta eta exp(i(Delta S/hbar+phi_cal)); probability is its calibrated quadrature scan.",
        "limits": "Overlap magnitude can reduce fringe contrast; a stipulated formula does not infer actual coherence or a physical emission mechanism.",
        "compute": _p066_f03,
    },
    {
        "key": "phase.p066.f04",
        "inputs": ["P066/F04", "P066/F03"],
        "operation": "substitute",
        "units": "dx and sigma_x have length units; dx squared over sigma_x squared is dimensionless.",
        "domain": "Equal-width Gaussian target packets with the stated position variance sigma_x squared and common output momentum.",
        "fixed": "The packet width sigma_x and the witness displacement dx=13T/36 before recombination.",
        "boundary": "Target spatial overlap only; radiation overlap eta remains an independent factor.",
        "claim": "The spatial overlap magnitude is exp(-dx squared/(8 sigma_x squared)) for the stated Gaussian example.",
        "limits": "Spatial closure does not equal total visibility and does not establish interference when other mode overlaps vanish.",
        "compute": _p066_f04,
    },
    {
        "key": "phase.p073.f01",
        "inputs": ["P073/F01", "P057/F01"],
        "operation": "substitute",
        "units": "c=1; E, a and b are energy units; x is length and I is energy times time in the declared unit slots.",
        "domain": "a>0 and E/a>(7+sqrt(33))/2; the listed three emissions occur at t=1,2,3 in one lab.",
        "fixed": "Emission schedule, initial rest target, signed momenta, and unit free-coasting slots.",
        "boundary": "The action includes the target's three free-coasting slots; photons are escaped and do not enter I.",
        "claim": "The stated b gives equal arrival positions and a finite action gap, while the final target is future timelike in the declared domain.",
        "limits": "A prescribed finite schedule and kinematic counterexample; it is not a material emission law or a visibility result.",
        "compute": _p073_f01,
    },
    {
        "key": "phase.p073.f03",
        "inputs": ["P073/F03", "P073/F02"],
        "operation": "bound",
        "units": "Angular distances and normalized visibility and error radii are dimensionless.",
        "domain": "Two settings with the P073/F03 independent closed-disk model; witness uses V1=V2=1 and eps1=eps2=sin(0.1).",
        "fixed": "The per-setting visibility, error radii, and candidate separation d=0.3 radians.",
        "boundary": "A finite ambiguity witness for the two-setting comparison with a common nuisance rotation.",
        "claim": "The witness has arc-radius sum 0.4 radians and d=0.3, so its overlap margin is negative and a common record is allowed.",
        "limits": "This exact witness checks one branch of the stated criterion; the general circle-arc result and the V=0 convention remain analytical inputs.",
        "compute": _p073_f03,
    },
    {
        "key": "phase.p073.f04",
        "inputs": ["P073/F04", "P073/F03"],
        "operation": "map",
        "units": "The action gap divided by hbar and gain differences are dimensionless; visibility and error radius are normalized.",
        "domain": "Equal positive visibility V and the specified gap Delta I/hbar=18/5 with the P073 finite gain menu.",
        "fixed": "Candidate action gap, gains 1, 1+5pi/18, 1+5pi/9, and equal visibility.",
        "boundary": "Two-setting phase discrimination with the common phase offset removed as stipulated in P073/F02-F04.",
        "claim": "Adjacent settings have half-turn separation and threshold V/sqrt(2); the widest pair aliases by a full turn and has zero separation.",
        "limits": "The gain menu uses a known candidate gap and the equal-visibility model; it is not a general experimental design claim.",
        "compute": _p073_f04,
    },
]
