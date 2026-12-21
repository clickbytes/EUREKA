"""Independent exact rank and nuisance-degeneracy controls for R82 T05."""
import sympy as sp


def main():
    q1, q2 = sp.Rational(1, 10), sp.Rational(1, 5)
    X, Y = sp.Rational(1, 50), sp.Rational(1, 100)
    D1, D2 = X + Y * q1, X + Y * q2
    M = sp.Matrix([[1, q1], [1, q2]])
    assert M.det() == q2 - q1 != 0
    assert M.inv() * sp.Matrix([D1, D2]) == sp.Matrix([X, Y])
    assert Y > 0
    dq = sp.sqrt(Y)
    dg = X / dq
    assert sp.simplify(dq * dg - X) == 0
    assert sp.simplify(dq**2 - Y) == 0
    # Probe row: eta = (g_N/a_bar) D_E DeltaQ/k, with k=1.
    DE, dQ = X + Y * q1, sp.Rational(1, 20)
    g_N = sp.Integer(1)
    alpha_E = dg + dq*q1
    qa, qb = sp.Rational(1, 10), sp.Rational(1, 20)
    aa = g_N*(1+alpha_E*(dg+dq*qa))
    ab = g_N*(1+alpha_E*(dg+dq*qb))
    abar = (aa+ab)/2
    eta = (aa-ab)/abar
    assert sp.simplify(eta*abar/(g_N*dQ)-DE) == 0
    # Clock ratio has unknown deltaK: identical reading under continuous rescaling.
    U, dK = sp.Rational(1, 1000), sp.Integer(3)
    obs = -dK * DE * U
    for c in (sp.Integer(2), sp.Rational(1, 3)):
        assert sp.simplify(-(dK / c) * (c * DE) * U - obs) == 0
    assert sp.Matrix([[DE, dK]]).rank() == 1
    assert sp.Matrix([[1, q1], [1, q1]]).det() == 0
    print(f"source inverse: Q=({q1},{q2}), D=({D1},{D2}) -> X={X}, Y={Y}; rank 2")
    print(f"free-fall check: D_E={DE}, DeltaQ={dQ}, k=1 -> eta={eta}")
    print(f"clock product: -DeltaK*D_E*U={obs}; rescaling witnesses preserve it; unknown sensitivity rank 1")
    print("equal source compositions: determinant 0; optical share adds no row absent a pinned coupling map")
    print("PASS")


if __name__ == "__main__":
    main()
