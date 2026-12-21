"""Exact symbolic controls for stable affine-instrument identification."""

import sympy as s


def zero(value):
    reduced = s.simplify(s.together(value))
    assert reduced == 0, reduced


def D(k, z):
    return 1 / s.sqrt(1 + (k * z) ** 2)


def check_three_setting_identifiability():
    k = s.symbols("k", positive=True)
    z1, z2 = s.symbols("z1 z2", positive=True)
    q = (1 - D(k, z1)) / (1 - D(k, z2))
    lower = s.limit(q, k, 0, dir="+")
    upper = s.limit(q, k, s.oo)
    assert lower == z1**2 / z2**2
    assert upper == 1

    # In u=z^2, each loss is an integral of this positive kernel.
    u, u1, u2 = s.symbols("u u1 u2", positive=True)
    x1, x2 = s.symbols("x1 x2", positive=True)
    log_likelihood_ratio = s.Rational(3, 2) * (
        s.log(1 + x1 * u) - s.log(1 + x2 * u)
    )
    derivative = s.diff(log_likelihood_ratio, u)
    zero(
        derivative
        + 3 * (x2 - x1) / (2 * (1 + x1 * u) * (1 + x2 * u))
    )
    assert s.simplify((1 + x1 * u) * (1 + x2 * u)).is_positive is True

    small_expected = (z1 / z2) ** 2 * (
        1 + s.Rational(3, 4) * (z2**2 - z1**2) * k**2
    )
    zero(s.series(q - small_expected, k, 0, 4).removeO())
    large_expected = 1 - (1 / z1 - 1 / z2) / k
    assert s.limit(k * (q - large_expected), k, s.oo) == 0


def check_unknown_common_scale_and_velocity_control():
    k, scale = s.symbols("k scale", positive=True)
    z = s.symbols("z", positive=True)
    zero(D(k, scale * z) - D(k * scale, z))

    t = s.symbols("t", positive=True)
    beta = t / s.sqrt(1 + t**2)
    z_at_fixed_speed = t / k
    zero(D(k, z_at_fixed_speed) - s.sqrt(1 - beta**2))
    assert s.simplify(s.diff(s.sqrt(1 - beta**2), k)) == 0


def check_missing_rest_zero_slope_and_repeats():
    k = s.symbols("k", positive=True)
    z1, z2 = s.symbols("z1 z2", positive=True)
    y1, y2 = s.symbols("y1 y2", real=True)
    gain_k = (y1 - y2) / (D(k, z1) - D(k, z2))
    offset_k = y1 - gain_k * D(k, z1)
    zero(offset_k + gain_k * D(k, z1) - y1)
    zero(offset_k + gain_k * D(k, z2) - y2)

    # Stable repeats are setting-invariant; symmetric reversal cancels linear offset drift.
    A, drift, gain = s.symbols("A drift gain", real=True)
    tj = s.symbols("t_j", real=True)
    left = A + drift * tj + gain * D(k, z1)
    right = A + drift * (5 - tj) + gain * D(k, z1)
    zero((left + right) / 2 - (A + s.Rational(5, 2) * drift + gain * D(k, z1)))

    # A zero instrument slope removes all shape information.
    zero((A + 0 * D(k, z1)) - A)


def check_b05_affine_root_is_distinct():
    A, S, b = s.symbols("A S b", real=True)
    z = s.symbols("z", real=True)
    root = D(s.Integer(1), z)
    observed_b05 = A + S * (b + (1 - b) * root)
    offset_new = A + S * b
    slope_new = S * (1 - b)
    zero(observed_b05 - (offset_new + slope_new * root))


def main():
    checks = (
        check_three_setting_identifiability,
        check_unknown_common_scale_and_velocity_control,
        check_missing_rest_zero_slope_and_repeats,
        check_b05_affine_root_is_distinct,
    )
    for check in checks:
        check()
        print(f"PASS {check.__name__}")
    print("PASS R129 exact controls: identifiability, aliases, degeneracies, drift cancellation, and B05 distinction")


if __name__ == "__main__":
    main()

# Explicit conditional P022/F03 observed-rate bridge.
k_shape, z_shape = s.symbols('k_shape z_shape',positive=True)
f_shape = 1+(s.sqrt(1+k_shape**2*z_shape**2)-1)/k_shape
R_shape = (1-k_shape)+k_shape*(f_shape-z_shape*f_shape.diff(z_shape))
assert s.simplify(R_shape-1/s.sqrt(1+k_shape**2*z_shape**2))==0
