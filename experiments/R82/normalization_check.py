"""Exact DD scalar-exchange normalization and E8b Cassini inversion controls."""
import mpmath as mp
import sympy as sp

G, M, r, mB, aE, aB, k = sp.symbols("G M r m_B alpha_E alpha_B k", positive=True)


def main():
    # DD TC1: kinetic multiplier k gives phi=-alpha_E GM/(k r).
    phi = -aE * G * M / (k * r)
    V = -G * M * mB / r + mB * aB * phi
    coeff = sp.simplify((V / (-G * M * mB / r) - 1) / (aE * aB))
    assert sp.simplify(coeff - 1 / k) == 0
    assert coeff.subs(k, 1) == 1
    assert coeff.subs(k, sp.Rational(1, 2)) == 2  # preserved wrong-normalization control
    assert sp.limit(coeff, k, sp.oo) == 0

    # E8b: central gamma-1 = 2.1e-5, sigma=2.3e-5; lower gamma at 2 sigma.
    gm1 = sp.Rational(21, 10**6)
    sigma = sp.Rational(23, 10**6)
    gamma_low = 1 + gm1 - 2 * sigma
    fmax = (1 - gamma_low) / 2
    assert gamma_low == sp.Rational(999975, 10**6)
    assert fmax == sp.Rational(125, 10**7)

    # Exact TC6 gamma-1=-2 d_g^2/(1+d_g^2); E8 gamma=1-2f.
    d2 = sp.symbols("d2", nonnegative=True)
    assert sp.solve(sp.Eq(2 * d2 / (1 + d2), 2 * fmax), d2)[0] == fmax / (1 - fmax)
    d2max = fmax / (1 - fmax)
    assert sp.simplify(d2max - fmax) == fmax**2 / (1 - fmax)
    fx = sp.symbols("f", nonnegative=True)
    assert sp.limit(fx / (1 - fx), fx, 0, dir="+") == 0
    Mratio = sp.sqrt(2 / d2max)  # TC5 mapping d_g^2=2 M_Pl^2/M_*^2
    Mratio_linear = sp.sqrt(2 / fmax)
    assert sp.simplify(Mratio - sp.sqrt(2 * (1 - fmax) / fmax)) == 0
    # Reconstruct the observational endpoint exactly.
    assert sp.simplify(1 - 2 * d2max / (1 + d2max) - gamma_low) == 0

    mp.mp.dps = 50
    f = mp.mpf(125) / mp.mpf(10**7)
    exact = mp.sqrt(2 * (1 - f) / f)
    linear = mp.sqrt(2 / f)
    rel_d2_correction = (f / (1 - f) - f) / f
    print("PASS DD TC1 exchange coefficient 1/k; k=1/2 negative control returns 2")
    print("PASS exact E8b two-sigma inversion and endpoint reconstruction")
    print("gamma_low, fmax, d_g^2_max =", str(gamma_low), str(fmax), str(d2max))
    print("Mstar/M_Pl exact, linearized, linear relative excess =", mp.nstr(exact, 18), mp.nstr(linear, 18), mp.nstr(linear / exact - 1, 12))
    print("d_g^2 linear relative correction =", mp.nstr(rel_d2_correction, 12))


if __name__ == "__main__":
    main()
