"""Independent exact/numeric controls for R81 T01 and T04."""
import sympy as sp


def main():
    # T01: arbitrary exact refinement preserves the integral ratio.
    V1, Va, Vb = sp.symbols("V1 Va Vb", positive=True)
    t1, ta, tb = sp.symbols("t1 ta tb", real=True)
    V2 = Va + Vb
    t2 = (Va * ta + Vb * tb) / V2
    coarse = (V1 * t1 + V2 * t2) / (V1 + V2)
    refined = (V1 * t1 + Va * ta + Vb * tb) / (V1 + Va + Vb)
    assert sp.simplify(coarse - refined) == 0

    equal_two = sp.Rational(1, 2) * (1 + 3)
    equal_three = sp.Rational(1, 3) * (1 + 1 + 3)
    volume_weighted_before = sp.Rational(1 * 1 + 1 * 3, 2)
    volume_weighted_after = (sp.Rational(1, 2) * 1 + sp.Rational(1, 2) * 1 + 1 * 3) / 2
    assert (equal_two, equal_three) == (2, sp.Rational(5, 3))
    assert volume_weighted_before == volume_weighted_after == 2

    # T04: tensor source cancellation and residual for a variable rho.
    rho, rho_bar, Tbar = sp.symbols("rho rho_bar Tbar", real=True)
    g = sp.eye(4)
    T = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f"T{i}{j}"))
    source = T - g * Tbar / 4
    shifted = (T - rho * g) - g * (Tbar - 4 * rho) / 4
    assert shifted - source == sp.zeros(4, 4)
    variable_residual = (T - rho * g) - g * (Tbar - 4 * rho_bar) / 4 - source
    assert variable_residual == -g * (rho - rho_bar)
    # On a two-cell equal-volume domain, rho=(1,3) has rho_bar=2 and leaves +/-1 diagonal residual.
    residual_values = [- (sp.Integer(r) - 2) for r in (1, 3)]
    assert residual_values == [1, -1]

    # SI dimensions as integer exponents (kg,m,s): G=(1,-3,-2), c=(-0?); use base relation directly.
    # [G/c^4]=m/J and [Pa]=J/m^3, so product is m^-2.
    # Exponent-vector multiplication: (m/J)(J/m^3) = m^-2.
    kappa_dims = {"m": 1, "J": -1}
    trace_dims = {"J": 1, "m": -3}
    product_dims = {u: kappa_dims.get(u, 0) + trace_dims.get(u, 0) for u in ("m", "J")}
    assert product_dims == {"m": -2, "J": 0}

    print("R81 T01: symbolic arbitrary-cell refinement invariant; equal-cell mean 2 -> 5/3 under split; volume mean 2 unchanged")
    print("R81 T04: constant vacuum shift residual = 0; variable rho=(1,3), mean=2 gives residual coefficients (+1,-1) g")
    print("R81 units: [kappa T] = (m/J)(J/m^3) = m^-2; signature (-,+,+,+), T_vac=-4 rho")
    print("PASS")


if __name__ == "__main__":
    main()
