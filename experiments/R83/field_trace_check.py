"""Massive conformal scalar pointwise trace and periodic-mode average controls."""
import mpmath as mp
import sympy as sp


def main():
    xi, m, phi, dphi2 = sp.symbols("xi m phi dphi2", real=True)
    trace = (6 * xi - 1) * dphi2 + (6 * xi - 2) * m**2 * phi**2
    conformal = sp.simplify(trace.subs(xi, sp.Rational(1, 6)))
    assert conformal == -m**2 * phi**2
    assert conformal.subs(phi, 0) == 0
    assert sp.simplify(conformal.subs(phi, 1)) == -m**2

    # For phi=Phi*cos(omega*t-k*x), on shell omega^2=k^2+m^2.
    Phi, omega, q = sp.symbols("Phi omega q", positive=True)
    # Full phase averages: <cos^2>=<sin^2>=1/2.
    trace_avg = -m**2 * Phi**2 / 2
    energy_avg = Phi**2 * omega**2 / 2
    momentum_avg = Phi**2 * omega * q / 2
    on_shell = sp.Eq(omega**2, q**2 + m**2)
    invariant_energy_sq = sp.simplify(energy_avg**2 - momentum_avg**2)
    invariant_energy_sq = sp.factor(invariant_energy_sq.subs(omega**2, q**2 + m**2))
    assert sp.simplify(invariant_energy_sq - Phi**4 * m**2 * (q**2 + m**2) / 4) == 0
    assert sp.simplify(trace_avg / energy_avg + m**2 / omega**2) == 0
    invariant_energy = Phi**2 * omega * m / 2
    assert sp.simplify(trace_avg / invariant_energy + m / omega) == 0
    assert sp.simplify(trace_avg.subs(q, 0).subs(omega, m) / energy_avg.subs(q, 0).subs(omega, m) + 1) == 0
    assert sp.simplify(trace_avg.subs(m, 0)) == 0
    assert sp.simplify(invariant_energy_sq.subs(m, 0)) == 0
    assert sp.simplify((energy_avg**2 - momentum_avg**2).subs(m, 0).subs(omega, q)) == 0
    assert sp.limit(-m / sp.sqrt(q**2 + m**2), m, 0, dir="+") == 0

    # Explicit massive harmonic node witness: trace vanishes at phi=0 but not identically.
    t, amp, omega0, x = sp.symbols("t amp omega0 x", real=True)
    mode = amp * sp.cos(omega0 * t - x * x * 0)  # spatially homogeneous rest mode
    local_trace = sp.simplify(-m**2 * mode**2)
    assert local_trace.subs(t, sp.pi / (2 * omega0)) == 0
    assert sp.simplify(local_trace.subs(t, 0) + m**2 * amp**2) == 0

    mp.mp.dps = 50
    m0, q0, A0 = mp.mpf(3), mp.mpf(4), mp.mpf(2)
    w0 = mp.sqrt(m0**2 + q0**2)
    Tbar = -m0**2 * A0**2 / 2
    Ebar = A0**2 * w0**2 / 2
    Pbar = A0**2 * w0 * q0 / 2
    Minv = mp.sqrt(Ebar**2 - Pbar**2)
    assert abs(Tbar / Ebar + m0**2 / w0**2) < mp.mpf("1e-48")
    assert abs(Tbar / Minv + m0 / w0) < mp.mpf("1e-48")
    assert abs(Tbar / Ebar + mp.mpf(9) / 25) < mp.mpf("1e-48")
    assert abs(Tbar / Minv + mp.mpf(3) / 5) < mp.mpf("1e-48")
    # Independent quadrature over one time period verifies the trace mean.
    period = 2 * mp.pi / w0
    tq = mp.quad(lambda tt: -m0**2 * A0**2 * mp.cos(w0 * tt)**2, [0, period]) / period
    assert abs(tq - Tbar) < mp.mpf("1e-48")
    print("PASS conformal massive trace is -m^2 phi^2; zeros are pointwise only")
    print("PASS periodic rest/traveling trace, lab energy, and invariant four-momentum ratios")
    print("m,k,omega, <T>, <E>, <P>, invariant E, T/E, T/E_inv =", *[mp.nstr(v, 16) for v in (m0, q0, w0, Tbar, Ebar, Pbar, Minv, Tbar/Ebar, Tbar/Minv)])


if __name__ == "__main__":
    main()
