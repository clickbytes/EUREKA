"""R219/F02–F03: exact amplitude-phase, ray and conserved flux controls."""
import sympy as sp


def same(left, right):
    assert sp.simplify(left - right) == 0, (left, right)


def grad(scalar, coords):
    return sp.Matrix([sp.diff(scalar, coord) for coord in coords])


def divergence(vector, coords):
    return sum(sp.diff(component, coord) for component, coord in zip(vector, coords))


def box_flat(scalar, coords):
    return -sp.diff(scalar, coords[0], 2) + sum(sp.diff(scalar, coord, 2) for coord in coords[1:])


def check():
    t, x, y = sp.symbols("x0 x1 x2", real=True)
    coords = (t, x, y)
    eta = sp.diag(-1, 1, 1)
    hbar, c, m0, alpha, kappa, k = sp.symbols("hbar c m0 alpha kappa k", positive=True)
    # Derive the real and imaginary split independently in a nonconstant
    # amplitude/phase family, dividing by the phase factor only on A>0.
    amplitude = sp.exp(alpha * t * x + kappa * y)
    phase = hbar * (k * t * y + alpha * x**2)
    wave = amplitude * sp.exp(sp.I * phase / hbar)
    p = grad(phase, coords)
    pvec = eta * p
    residual = box_flat(wave, coords) / wave
    expected_real = box_flat(amplitude, coords) / amplitude - p.dot(pvec) / hbar**2
    expected_imag = divergence(amplitude**2 * pvec, coords) / (hbar * amplitude**2)
    same(sp.re(sp.simplify(residual)), expected_real)
    same(sp.im(sp.simplify(residual)), expected_imag)
    # Exact spacelike phase with positive material mass on kappa>k.
    spacelike_wave = sp.exp(kappa * x + sp.I * k * y)
    same(box_flat(spacelike_wave, coords) / spacelike_wave, kappa**2 - k**2)
    spacelike_p = grad(hbar * k * y, coords)
    same(spacelike_p.dot(eta * spacelike_p), hbar**2 * k**2)
    # Exact null phase at positive material mass.
    null_wave = sp.exp(kappa * y + sp.I * k * (x - t))
    same(box_flat(null_wave, coords) / null_wave, kappa**2)
    null_p = grad(hbar * k * (x - t), coords)
    same(null_p.dot(eta * null_p), 0)
    # Four-dimensional conformal background with a null-coordinate exponential.
    # Fields independent of x^2,x^3; density factor is nonetheless Omega^4.
    Omega = sp.exp(alpha * (t - x) / 2)
    K = m0 * c / 2
    exponent = sp.exp(alpha * (t - x))
    mass = m0 * Omega
    S = -K * (exponent / alpha + t + x)
    p = grad(S, coords)
    pvec = eta * p
    same(p.dot(pvec), -mass**2 * c**2)
    same(divergence(pvec, coords), 0)
    bare_wave = sp.exp(sp.I * S / hbar)
    same(box_flat(bare_wave, coords) / bare_wave, mass**2 * c**2 / hbar**2)
    # Exact force from the eikonal shell, without relying on the differentiated
    # shell argument: coordinate directional derivatives of the explicit U.
    U = pvec / mass
    mass_gradient = grad(sp.log(mass), coords)
    projector = sp.eye(3) + U * (eta * U).T / c**2
    actual_acc = U.jacobian(coords) * U
    expected_acc = -c**2 * projector * eta * mass_gradient
    for actual, expected in zip(actual_acc, expected_acc):
        same(actual, expected)
    same(U.dot(eta * U), -c**2)
    same(divergence(U, coords) + U.dot(mass_gradient), 0)
    same(divergence(mass * U, coords), 0)
    same(box_flat(Omega, coords), 0)
    # Direct density-form transformed scalar wave operator.
    wave_tilde = bare_wave / Omega
    box_tilde = divergence(Omega**2 * eta * grad(wave_tilde, coords), coords) / Omega**4
    same(box_tilde / wave_tilde, m0**2 * c**2 / hbar**2)
    # Compute transformed current from bilinear definition.
    bilinear = hbar / (2 * sp.I) * (sp.conjugate(wave_tilde) * grad(wave_tilde, coords)
                                   - wave_tilde * grad(sp.conjugate(wave_tilde), coords))
    j_tilde = Omega**(-2) * eta * bilinear
    for actual, expected in zip(j_tilde, Omega**(-4) * pvec):
        same(actual, expected)
    same(divergence(Omega**4 * j_tilde, coords), 0)
    same(Omega * j_tilde[0] * Omega**3, pvec[0])
    # Positive-frequency interference gives a negative local signed density.
    phase1 = -m0 * c * t
    phase2 = -3 * m0 * c * t + 2 * sp.sqrt(2) * m0 * c * x
    mode1 = sp.exp(sp.I * phase1 / hbar)
    mode2 = sp.exp(sp.I * phase2 / hbar)
    same(box_flat(mode1, coords) / mode1, m0**2 * c**2 / hbar**2)
    same(box_flat(mode2, coords) / mode2, m0**2 * c**2 / hbar**2)
    combined = 2 * mode1 - mode2
    j0 = -hbar / (2 * sp.I) * (sp.conjugate(combined) * sp.diff(combined, t)
                               - combined * sp.diff(sp.conjugate(combined), t))
    same(combined.subs({t: 0, x: 0}), 1)
    same(j0.subs({t: 0, x: 0}), -m0 * c)
    print("R219 F02/F03 amplitude-phase, ray force, spacelike/null exclusions, conformal flux and signed density PASS")


if __name__ == "__main__":
    check()
