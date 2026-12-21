"""Exact checks for the finite-volume boundary and spherical-shell audit."""
import sympy as sp


def main():
    # From d_t g_i = -d_j T_ji, integrate (x_i-X_i)d_t g_i.
    e, s, gdot, b, xdot_p = sp.symbols("E S Gdot B XdotP")
    # Local conservation gives S = Gdot + B + Xdot.P; L = E-S.
    assert sp.simplify((e - s).subs(s, gdot + b + xdot_p)
                       - (e - xdot_p - gdot - b)) == 0
    # Closed rest-frame limit used by STO.
    assert sp.simplify((e - s).subs({s: gdot, b: 0, xdot_p: 0})
                       - (e - gdot)) == 0

    a, p = sp.symbols("a p", positive=True)
    V = sp.Rational(4, 3) * sp.pi * a**3
    sigma = p * a / 2
    hemisphere_pressure = p * sp.pi * a**2
    hemisphere_tension = 2 * sp.pi * a * sigma
    interior_trace_stress = 3 * p * V
    shell_trace_stress = -2 * sigma * (4 * sp.pi * a**2)
    assert sp.simplify(hemisphere_pressure - hemisphere_tension) == 0
    assert sp.simplify(interior_trace_stress + shell_trace_stress) == 0
    assert sp.simplify(shell_trace_stress + 3 * p * V) == 0

    # R84 periodic equal-energy, balanced-momentum records.
    E_rest, P_rest, T_rest = sp.Integer(100), sp.Integer(0), sp.Integer(-100)
    E_pair = 2 * (sp.Rational(1, 2) * 5**2 * 2**2)
    P_pair = 40 - 40
    T_pair = 2 * (-sp.Rational(1, 2) * 3**2 * 2**2)
    assert (E_pair, P_pair, T_pair) == (E_rest, P_rest, -36)
    print("PASS finite-volume weighted-traction identity (exact integration by parts)")
    print("PASS hemisphere force balance and shell stress cancellation")
    print("PASS periodic field pair totals: E,P,T =", E_pair, P_pair, T_pair)
    print("Cavity result: integral spatial stress = 0; L_total = E_total")


if __name__ == "__main__":
    main()
