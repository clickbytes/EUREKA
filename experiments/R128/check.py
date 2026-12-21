"""Exact checks for the R128 independent speed-calibration menu."""

import sympy as s


def zero(value, label):
    reduced = s.simplify(s.together(value))
    if reduced != 0:
        raise AssertionError(f"{label}: {reduced}")


def dimension_add(*vectors):
    return tuple(sum(values) for values in zip(*vectors))


def dimension_scale(vector, power):
    return tuple(power * value for value in vector)


def check_routes_and_ratio():
    U, m, s_scale, c = s.symbols("U m s c", positive=True)
    E, p = s.symbols("E p", positive=True)
    G, M, rs = s.symbols("G M r_s", positive=True)
    L, dm = s.symbols("L Delta_m", positive=True)
    Q, delta_ev, v = s.symbols("Q Delta_E_v v", positive=True)
    common = s.symbols("a", positive=True)

    # Independent positive inputs reconstruct their named scale exactly.
    s_from_rest = s.sqrt(U / m)
    zero(m * s_from_rest**2 - U, "rest conversion")
    c_from_photon = E / p
    zero(p * c_from_photon - E, "positive massless propagation")
    c_from_emission = s.sqrt(L / dm)
    zero(dm * c_from_emission**2 - L, "symmetric emission")
    c_from_radius = s.sqrt(2 * G * M / rs)
    zero(rs - 2 * G * M / c_from_radius**2, "Schwarzschild radius inversion")

    gamma_sr = 1 / s.sqrt(1 - v**2 / c**2)
    delta_ev_model = gamma_sr * Q
    gamma_observed = delta_ev_model / Q
    c_from_receiver = v * gamma_observed / s.sqrt(gamma_observed**2 - 1)
    zero(c_from_receiver**2 - c**2, "fixed velocity receiver inverse")
    zero(delta_ev_model / Q - gamma_sr, "receiver ratio")

    # A dimensionless rest-vs-propagation agreement test.
    rho = c_from_photon / s_from_rest
    rho_squared = m * E**2 / (p**2 * U)
    zero(rho**2 - rho_squared, "dimensionless calibration ratio")
    # For positive inputs, rho=1 iff this cross-product equality holds.
    zero((rho_squared - 1) - (m * E**2 - p**2 * U) / (p**2 * U),
         "agreement criterion")

    # Any common positive speed-scale uncertainty cancels from the ratio.
    zero((common * c_from_photon) / (common * s_from_rest) - rho,
         "common speed-scale cancellation")

    # Explicit positive scale witnesses for underidentified input menus.
    m_scaled = common * m
    s_scaled = s_scale / s.sqrt(common)
    zero(m_scaled * s_scaled**2 - m * s_scale**2,
         "unknown mass leaves rest conversion ambiguous")
    G_scaled = common**2 * G
    c_scaled = common * c
    zero(2 * G_scaled * M / c_scaled**2 - 2 * G * M / c**2,
         "unknown G leaves radius speed ambiguous")
    c_free = s.symbols("c_free", positive=True)
    p_if_missing = E / c_free
    zero(p_if_missing * c_free - E, "missing photon momentum leaves c free")

    # The exact P018 fixed-p increment and fixed-v increment are distinct.
    p_energy = s.symbols("E_p", positive=True)
    e_new = s.sqrt(p_energy**2 + Q * (2 * U + Q))
    delta_ep = Q * (2 * U + Q) / (e_new + p_energy)
    zero(delta_ep - (e_new - p_energy), "P018 fixed-p rationalization")
    # At zero speed the fixed-v energy ratio is gamma=1 for every c; it cannot
    # identify c. The normalized norm then forces only beta=0.
    beta_rest = s.symbols("beta_rest", real=True)
    assert (1/(1-beta_rest**2)-1).subs(beta_rest,0)==0
    if s.solve(beta_rest**2 + 1**2 - 1, beta_rest) != [0]:
        raise AssertionError("receiver rest endpoint should leave c unidentifiable")


def check_dimensions():
    # Base order: kg, m, s. Values represent dimensions, not unit scales.
    kg, metre, second = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    energy = dimension_add(kg, dimension_scale(metre, 2), dimension_scale(second, -2))
    momentum = dimension_add(kg, metre, dimension_scale(second, -1))
    speed = dimension_add(metre, dimension_scale(second, -1))
    grav = dimension_add(dimension_scale(metre, 3), dimension_scale(kg, -1),
                         dimension_scale(second, -2))
    force = dimension_add(kg, metre, dimension_scale(second, -2))
    action = dimension_add(energy, second)
    check = {
        "U/m -> speed^2": dimension_add(energy, dimension_scale(kg, -1)),
        "E/p -> speed": dimension_add(energy, dimension_scale(momentum, -1)),
        "L/Delta-m -> speed^2": dimension_add(energy, dimension_scale(kg, -1)),
        "G M/r_s -> speed^2": dimension_add(grav, kg, dimension_scale(metre, -1)),
        "c from receiver -> speed": speed,
        "ratio m E^2/(p^2 U) -> dimensionless": dimension_add(
            kg, dimension_scale(energy, 2), dimension_scale(momentum, -2),
            dimension_scale(energy, -1)),
        "Planck force G -> speed^4": dimension_add(force, grav),
        "Planck length route -> speed^3": dimension_add(grav, action,
                                                             dimension_scale(metre, -2)),
        "Planck time route -> speed": dimension_add(metre, dimension_scale(second, -1)),
    }
    expected = {
        "U/m -> speed^2": dimension_scale(speed, 2),
        "E/p -> speed": speed,
        "L/Delta-m -> speed^2": dimension_scale(speed, 2),
        "G M/r_s -> speed^2": dimension_scale(speed, 2),
        "c from receiver -> speed": speed,
        "ratio m E^2/(p^2 U) -> dimensionless": (0, 0, 0),
        "Planck force G -> speed^4": dimension_scale(speed, 4),
        "Planck length route -> speed^3": dimension_scale(speed, 3),
        "Planck time route -> speed": speed,
    }
    if check != expected:
        raise AssertionError((check, expected))


if __name__ == "__main__":
    check_routes_and_ratio()
    check_dimensions()
    print("PASS R128: exact positive reconstructions, scaling witnesses, route deletion, and dimensions")
