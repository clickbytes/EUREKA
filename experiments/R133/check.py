"""Exact stress-tensor boost and closure controls for R133."""

import sympy as s


def zero(value, label):
    if isinstance(value, s.MatrixBase):
        reduced = value.applyfunc(lambda item: s.simplify(s.together(item)))
        if reduced != s.zeros(*reduced.shape):
            raise AssertionError(f"{label}: {reduced}")
        return
    reduced = s.simplify(s.together(value))
    if reduced != 0:
        raise AssertionError(f"{label}: {reduced}")


def boost_matrix(beta, n):
    gamma = 1 / s.sqrt(1 - beta**2)
    spatial = s.eye(3) + (gamma - 1) * (n * n.T)
    first_row = s.Matrix([[gamma]]) .row_join((gamma * beta * n).T)
    lower = (gamma * beta * n).row_join(spatial)
    return first_row.col_join(lower), gamma


def integrated_boost(E0, sigma, beta, n):
    gamma = 1 / s.sqrt(1 - beta**2)
    longitudinal_stress = (n.T * sigma * n)[0]
    energy = gamma * (E0 + beta**2 * longitudinal_stress)
    column = sigma * n
    transverse = column - longitudinal_stress * n
    momentum_c = gamma * beta * (E0 + longitudinal_stress) * n + beta * transverse
    return energy, momentum_c


def check_tensor_transform():
    E0, beta = s.symbols("E0 beta", positive=True)
    xx, yy, zz, xy, xz, yz = s.symbols("Sxx Syy Szz Sxy Sxz Syz", real=True)
    sigma = s.Matrix([[xx, xy, xz], [xy, yy, yz], [xz, yz, zz]])
    rest = s.zeros(4)
    rest[0, 0] = E0
    rest[1:4, 1:4] = sigma
    n = s.Matrix([1, 0, 0])
    boost, gamma = boost_matrix(beta, n)
    # The moving slice has volume dV'=dV/gamma.
    transformed = boost * rest * boost.T / gamma
    energy, momentum_c = integrated_boost(E0, sigma, beta, n)
    zero(transformed[0, 0] - energy, "boosted integrated energy")
    zero(transformed[0, 1] - momentum_c[0], "longitudinal momentum")
    zero(transformed[0, 2] - momentum_c[1], "transverse momentum")
    zero(transformed[0, 3] - momentum_c[2], "transverse momentum z")
    zero(energy.subs(beta, 0) - E0, "zero-velocity energy")
    for i in range(3):
        zero(momentum_c[i].subs(beta, 0), "zero-velocity momentum")


def check_isotropic_and_field_stresses():
    E0, beta, W = s.symbols("E0 beta W", positive=True)
    gamma = 1 / s.sqrt(1 - beta**2)
    n_x = s.Matrix([1, 0, 0])
    isotropic = (E0 / 3) * s.eye(3)
    energy_iso, momentum_iso = integrated_boost(E0, isotropic, beta, n_x)
    zero(energy_iso - gamma * E0 * (1 + beta**2 / 3), "isotropic radiation energy")
    zero(momentum_iso - s.Matrix([4 * gamma * beta * E0 / 3, 0, 0]),
         "isotropic radiation momentum")

    # Static electric field at 45 degrees in the x-y plane. For energy W,
    # Maxwell stress has Sigma_xx=Sigma_yy=0, Sigma_xy=-W, Sigma_zz=W.
    field_sigma = s.Matrix([[0, -W, 0], [-W, 0, 0], [0, 0, W]])
    zero(s.trace(field_sigma) - W, "Maxwell trace consistency")
    field_energy, field_momentum_c = integrated_boost(W, field_sigma, beta, n_x)
    zero(field_energy - gamma * W, "anisotropic field energy under x boost")
    zero(field_momentum_c - s.Matrix([gamma * beta * W, -beta * W, 0]),
         "anisotropic field momentum sign and transverse component")
    zero(field_energy.subs(beta, 0) - W, "field zero-velocity energy")
    zero(field_momentum_c.subs(beta, 0), "field zero-velocity momentum")

    # Full-system cancellation restores four-vector transformation.
    wall_sigma = -field_sigma
    total_energy, total_momentum_c = integrated_boost(W + s.symbols("Wwall", positive=True),
                                                       field_sigma + wall_sigma,
                                                       beta, n_x)
    Wwall = next(symbol for symbol in total_energy.free_symbols if symbol.name == "Wwall")
    zero(total_energy - gamma * (W + Wwall), "closed total energy")
    zero(total_momentum_c - s.Matrix([gamma * beta * (W + Wwall), 0, 0]),
         "closed total momentum")


def check_directional_identifiability():
    S = s.symbols("S", real=True)
    shear = s.Matrix([[0, S, 0], [S, 0, 0], [0, 0, 0]])
    axes = [s.eye(3)[:, i] for i in range(3)]
    for direction in axes:
        zero((direction.T * shear * direction)[0], "axis-only longitudinal miss")
    diagonal = s.Matrix([1, 1, 0]) / s.sqrt(2)
    zero((diagonal.T * shear * diagonal)[0] - S, "off-axis stress detection")

    # Six selected longitudinal directions determine every symmetric 3x3 tensor.
    a, b, d, x, y, z = s.symbols("a b d x y z", real=True)
    general = s.Matrix([[a, x, y], [x, b, z], [y, z, d]])
    directions = [s.Matrix([1, 0, 0]), s.Matrix([0, 1, 0]), s.Matrix([0, 0, 1]),
                  s.Matrix([1, 1, 0]) / s.sqrt(2),
                  s.Matrix([1, 0, 1]) / s.sqrt(2),
                  s.Matrix([0, 1, 1]) / s.sqrt(2)]
    readings = [(n.T * general * n)[0] for n in directions]
    solution = s.solve(readings, (a, b, d, x, y, z), dict=True)
    if solution != [{a: 0, b: 0, d: 0, x: 0, y: 0, z: 0}]:
        raise AssertionError(f"six directional readings did not determine stress: {solution}")
    if len(readings) < 6:
        raise AssertionError("the symmetric tensor has six independent entries")


def main():
    check_tensor_transform()
    check_isotropic_and_field_stresses()
    check_directional_identifiability()
    print("PASS R133 exact boosts, isotropic/anisotropic signs, zero speed, and directional identifiability")


if __name__ == "__main__":
    main()
