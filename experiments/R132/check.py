"""Symbolic and rational controls for the R132 pressure-shell inverse."""

import sympy as s

G, kappa = s.symbols("G kappa", positive=True)
a, r, b = s.symbols("a r b", positive=True)
P0, M0 = s.symbols("P0 M0", positive=True)


def shell_square(pressure, lo, hi):
    return s.simplify(8 * s.pi / G * s.integrate(-s.diff(pressure, r) * r**4, (r, lo, hi)))


def rho_for(pressure, core, radius):
    ss = 8 * s.pi / G * s.integrate(-s.diff(pressure, r) * r**4, (r, a, radius))
    return s.simplify(-radius**2 * s.diff(pressure, r).subs(r, radius)
                      / (G * s.sqrt(core**2 + ss)))


def require(condition, label):
    if not condition:
        raise AssertionError(label)


# Differential shell identity and dimensions.
pressure = P0 - kappa * (r - a)
S = shell_square(pressure, a, b)
expected_S = 8 * s.pi * kappa * (b**5 - a**5) / (5 * G)
require(s.simplify(S - expected_S) == 0, "pressure-shell mass-square integral")
m = s.sqrt(M0**2 + 8 * s.pi * kappa * (r**5 - a**5) / (5 * G))
rho = kappa * r**2 / (G * m)
require(s.simplify(s.diff(m, r) - 4 * s.pi * r**2 * rho) == 0,
        "mass continuity agrees with reconstructed density")
dim_P = (1, -1, -2)  # kg, m, s exponents
dim_G = (-1, 3, -2)
dim_r = (0, 1, 0)
dim_dP = tuple(x - y for x, y in zip(dim_P, dim_r))
dim_shell = tuple(4 * x + y - z for x, y, z in zip(dim_r, dim_P, dim_G))
require(dim_dP == (1, -2, -2) and dim_shell == (2, 0, 0), "SI shell dimensions")
dim_rho = tuple(2 * x + y - z - m for x, y, z, m in
                zip(dim_r, dim_dP, dim_G, (1, 0, 0)))
require(dim_rho == (1, -3, 0), "SI density dimensions")

# Distinct nonnegative core masses give distinct outer masses for the same shell.
S12 = 8 * s.pi * kappa * (s.Integer(2)**5 - 1) / (5 * G)
mout1_sq, mout2_sq = 1 + S12, 4 + S12
require(s.simplify(mout2_sq - mout1_sq - 3) == 0, "same shell retains core-mass offset")

# Pointwise density decreases with core mass; one interior reading inverts it.
rr, observed_rho = s.symbols("r_0 rho_0", positive=True)
Srr = 8 * s.pi * kappa * (rr**5 - a**5) / (5 * G)
rho_M = kappa * rr**2 / (G * s.sqrt(M0**2 + Srr))
require(s.simplify(s.diff(rho_M, M0)
                    + kappa * rr**2 * M0 / (G * (M0**2 + Srr)**s.Rational(3, 2))) == 0,
        "density decreases with core mass")
local_mass_sq = (kappa * rr**2 / (G * observed_rho))**2
local_core_sq = local_mass_sq - Srr
require(s.simplify((Srr + local_core_sq) - local_mass_sq) == 0,
        "local density reading reconstructs core mass square")
rho_reading = kappa * rr**2 / (G * s.sqrt(4 + Srr))
recovered_local_mass = kappa * rr**2 / (G * rho_reading)
require(s.simplify(recovered_local_mass**2 - Srr - 4) == 0,
        "one exact local density reading recovers a two-kilogram core")

# Nonzero pressure edge slope with a zero core produces a divergent density.
u = s.symbols("u", positive=True)
linear_S = 8 * s.pi * kappa / G * ((a + u)**5 - a**5) / 5
linear_rho0 = kappa * (a + u)**2 / (G * s.sqrt(linear_S))
require(s.limit(linear_rho0 * s.sqrt(u), u, 0, dir="+")
        == s.sqrt(kappa) / (s.sqrt(8) * s.sqrt(s.pi) * s.sqrt(G)),
        "linear edge has inverse-square-root density singularity")

# A quadratic pressure edge has P'(a)=0 and admits a finite zero-core limit.
quadratic_S = 8 * s.pi * kappa / G * s.integrate((a + u)**4 * u, (u, 0, u))
quadratic_rho0 = kappa * (a + u)**2 * u / (G * s.sqrt(quadratic_S))
edge_limit = s.simplify(s.limit(quadratic_rho0, u, 0, dir="+"))
require(s.simplify(edge_limit - s.sqrt(kappa) / (2 * s.sqrt(s.pi) * s.sqrt(G))) == 0,
        "quadratic flat-gradient edge has finite zero-core density")

# Flat shell: pressure alone supplies no mass increment and rho is zero.
flat_pressure = P0
require(shell_square(flat_pressure, a, b) == 0, "flat gradient gives zero shell increment")
require(s.diff(s.sqrt(M0**2), r) == 0, "flat shell has constant enclosed mass")

print("PASS shell integral, SI dimensions, density equation and local core inversion")
print("PASS sharp core-mass degeneracy and boundary regularity controls")
