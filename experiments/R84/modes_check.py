"""Sharp spectral-speed bounds and equal-(E,P), unequal-trace controls."""
import mpmath as mp
import sympy as sp


def main():
    m, w1, w2, v1, v2 = sp.symbols("m w1 w2 v1 v2", positive=True)
    ratio = -(w1 * (1 - v1**2) + w2 * (1 - v2**2)) / (w1 + w2)
    ratio_reduced = sp.simplify(ratio + 1)
    assert sp.simplify(ratio_reduced - (w1 * v1**2 + w2 * v2**2) / (w1 + w2)) == 0
    # The normalized weights are positive: their weighted speed-square mean lies in the spectral interval.
    vlo, vhi, q = sp.symbols("v_lo v_hi q", nonnegative=True)
    assert sp.simplify((1 - q) * vlo**2 + q * vhi**2 - vlo**2 - q * (vhi**2 - vlo**2)) == 0
    assert sp.simplify(vhi**2 - ((1 - q) * vlo**2 + q * vhi**2) - (1 - q) * (vhi**2 - vlo**2)) == 0
    # Equality at either bound is attained by putting all energy at that speed endpoint.

    # One exact rest record versus a symmetric traveling pair, with same mass and same E,P.
    m0, k0 = sp.Rational(3), sp.Rational(4)
    omega0 = sp.sqrt(m0**2 + k0**2)
    amp_rest_sq = sp.Rational(200, 9)  # E=Phi^2*m^2/2=100
    Erest = amp_rest_sq * m0**2 / 2
    Prest = sp.Integer(0)
    Trest = -amp_rest_sq * m0**2 / 2
    amp_travel_sq = sp.Integer(4)
    Eeach = amp_travel_sq * omega0**2 / 2
    Peach = amp_travel_sq * omega0 * k0 / 2
    T_each = -amp_travel_sq * m0**2 / 2
    Epair, Ppair, Tpair = 2 * Eeach, Peach - Peach, 2 * T_each
    assert Erest == Epair == 100
    assert Prest == Ppair == 0
    assert Trest == -100 and Tpair == -36 and Trest != Tpair

    mp.mp.dps = 50
    m_mp, k_mp = mp.mpf(3), mp.mpf(4)
    om = mp.sqrt(m_mp**2 + k_mp**2)
    speed = k_mp / om
    trace_ratio = -(m_mp / om) ** 2
    assert abs(trace_ratio - (speed**2 - 1)) < mp.mpf("1e-48")
    assert abs(trace_ratio - mp.mpf("-0.36")) < mp.mpf("1e-48")
    assert abs(mp.mpf(Erest) - mp.mpf(Epair)) == 0
    assert abs(mp.mpf(Trest) - mp.mpf(Tpair)) == 64
    print("PASS spectral-speed trace/energy bound and sharp endpoint equality")
    print("PASS equal-energy/equal-momentum records have different traces")
    print("m,k,omega,speed, trace ratio traveling =", *[mp.nstr(x, 16) for x in (m_mp, k_mp, om, speed, trace_ratio)])
    print("rest E,P,T; symmetric-pair E,P,T =", Erest, Prest, Trest, Epair, Ppair, Tpair)


if __name__ == "__main__":
    main()
