"""Exact controls for R217/F04–F05, independent of upstream scripts."""
import sympy as sp


def nonzero(value):
    return sp.simplify(value) != 0


def equal(left, right):
    assert sp.simplify(left - right) == 0, (left, right)


def invert_ratio(numerator_row, denominator_row, ratio):
    a, b = numerator_row
    d, e = denominator_row
    if not nonzero(b * d - a * e):
        raise ValueError("proportional composition rows")
    denominator = sp.sympify(ratio * e - b)
    if not nonzero(denominator):
        raise ValueError("infinite ratio parameter")
    z = sp.cancel((a - ratio * d) / denominator)
    if z.is_positive is not True:
        raise ValueError("nonpositive or undecided reconstructed z")
    return z


def q(row, z):
    return row[0] + row[1] * z


def doubles_solution(i, j, k, double_i, double_k):
    d_i = i[1] * j[0] - i[0] * j[1]
    d_k = k[1] * j[0] - k[0] * j[1]
    d_ik = i[1] * k[0] - i[0] * k[1]
    if not all(nonzero(d) for d in (d_i, d_k, d_ik)):
        raise ValueError("composition rank failure")
    if min(double_i, double_k) <= 0:
        raise ValueError("nonpositive count ratio")
    if double_i == 1 or double_k == 1:
        if double_i == double_k:
            return None
        raise ValueError("inconsistent stationary branch")
    r = sp.cancel(sp.Rational(d_k, d_i) * (double_i - 1) / (double_k - 1))
    first = invert_ratio(k, i, r)
    second = invert_ratio(i, j, double_i * q(i, first) / q(j, first))
    equal(double_k, q(k, second) * q(j, first) / (q(k, first) * q(j, second)))
    return first, second


def reject(call):
    try:
        call()
    except ValueError:
        return
    raise AssertionError("forbidden branch was accepted")


def check():
    a, b, d, e, z, w = sp.symbols("a b d e z w", positive=True)
    f = b * z / (a + b * z)
    h = e * z / (d + e * z)
    ratio = (a + b * z) / (d + e * z)
    equal(z * sp.diff(sp.log(ratio), z), f - h)
    equal(z * sp.diff(f, z), f * (1 - f))
    equal(z * sp.diff(z * sp.diff(sp.log(ratio), z), z), (f - h) * (1 - f - h))
    equal(sp.diff(ratio, z), (b * d - a * e) / (d + e * z) ** 2)
    double = (a + b * w) * (d + e * z) / ((a + b * z) * (d + e * w))
    equal(double - 1, (b * d - a * e) * (w - z) / ((a + b * z) * (d + e * w)))
    # Exact three-row witness including pure reference response.
    rows = (1, 1), (1, 0), (1, 2)
    i, j, k = rows
    for first, second in [(sp.Rational(1), sp.Rational(2)), (sp.Rational(2), sp.Rational(1)), (sp.Rational(5, 3), sp.Rational(7, 9))]:
        for numerator, denominator, third in [(i, j, k), (j, i, k), (k, j, i)]:
            double_i = q(numerator, second) * q(denominator, first) / (q(numerator, first) * q(denominator, second))
            double_k = q(third, second) * q(denominator, first) / (q(third, first) * q(denominator, second))
            assert doubles_solution(numerator, denominator, third, double_i, double_k) == (first, second)
    assert doubles_solution(i, j, k, 1, 1) is None
    reject(lambda: doubles_solution(i, j, k, sp.Rational(1), sp.Rational(2)))
    reject(lambda: doubles_solution(i, j, (2, 2), sp.Rational(2), sp.Rational(3)))
    reject(lambda: invert_ratio(i, j, sp.Rational(1)))
    reject(lambda: invert_ratio(i, j, sp.Rational(1, 2)))
    equal(invert_ratio((1, 0), (0, 1), sp.Rational(2, 3)), sp.Rational(3, 2))
    reject(lambda: invert_ratio((1, 0), (0, 1), sp.Rational(0)))
    # Basis transformation and its induced nonlinear change of delta.
    epsilon = sp.symbols("epsilon", positive=True)
    Lambda, v = sp.symbols("Lambda v", positive=True)
    equal(a * (Lambda - epsilon * v) + (b + epsilon * a) * v, a * Lambda + b * v)
    transformed = z / (1 - epsilon * z)
    phi_prime = z * sp.diff(sp.log(transformed), z)
    equal(phi_prime, 1 / (1 - epsilon * z))
    equal(z * sp.diff(phi_prime, z), epsilon * z / (1 - epsilon * z) ** 2)
    f_new = (b + epsilon * a) * v / (a * Lambda + b * v)
    equal(f_new.subs(v, z * Lambda), f + epsilon * z * (1 - f))
    fn = f + epsilon * z * (1 - f)
    hn = h + epsilon * z * (1 - h)
    equal((fn - hn) * phi_prime, f - h)
    # Verify both Hessian coefficients separately.
    equal((fn - hn) * (z * sp.diff(phi_prime, z) + (1 - fn - hn) * phi_prime**2),
          (f - h) * (1 - f - h))
    x, L = sp.symbols("x L", real=True, nonzero=True)
    original = x / L
    altered = original - sp.log(1 - sp.exp(original) / 2)
    equal(altered.subs(x, 0), sp.log(2))
    equal(sp.diff(altered, x).subs(x, 0), 2 / L)
    equal(sp.diff(altered, x, 2).subs(x, 0), 2 / L**2)
    print("R217 F04/F05 clock ratios, finite-point inversion, forbidden branches and mass-basis ambiguity PASS")


if __name__ == "__main__":
    check()
