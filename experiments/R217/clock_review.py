"""Independent exact endpoint and reparameterization controls for R217."""

from fractions import Fraction as F
import sympy as sp


def evaluate(row, z):
    a, b = row
    return a + b*z


def determinant(row, reference):
    a, b = row
    aj, bj = reference
    return b*aj - a*bj


def inverse_pair(numerator, denominator, ratio):
    ai, bi = numerator
    aj, bj = denominator
    divisor = ratio*bj-bi
    if not divisor:
        raise ValueError("No finite ratio")
    z = (ai-ratio*aj)/divisor
    if z <= 0:
        raise ValueError("Ratio outside positive domain")
    return z


def doubles(rows, zp, zq):
    ref = rows[1]
    return tuple(evaluate(s, zq)*evaluate(ref, zp) /
                 (evaluate(s, zp)*evaluate(ref, zq))
                 for s in (rows[0], rows[2]))


def inverse(rows, di, dk):
    i, j, k = rows
    if di <= 0 or dk <= 0 or not all(
        determinant(rows[s], rows[t]) for s, t in [(0, 1), (0, 2), (1, 2)]
    ):
        raise ValueError("Outside independent positive domain")
    if di == dk == 1:
        return None
    if di == 1 or dk == 1:
        raise ValueError("Mixed stationary and nonstationary data")
    r = determinant(k, j)/determinant(i, j)*(di-1)/(dk-1)
    zp = inverse_pair(k, i, r)
    zq = inverse_pair(i, j, di*evaluate(i, zp)/evaluate(j, zp))
    if doubles(rows, zp, zq) != (di, dk):
        raise ValueError("Residual incompatible")
    return zp, zq


def rates(rows, z, gains, common):
    return [gain*common*evaluate(row, z) for gain, row in zip(gains, rows)]


def verify_rates(rows, rates_p, rates_q, zp, zq):
    common_p = F(7)
    common_q = common_p*rates_q[1]/rates_p[1]*evaluate(rows[1], zp)/evaluate(rows[1], zq)
    gains = [rp/(common_p*evaluate(row, zp)) for rp, row in zip(rates_p, rows)]
    assert all(g > 0 for g in gains)
    assert rates(rows, zp, gains, common_p) == rates_p
    assert rates(rows, zq, gains, common_q) == rates_q


def exact_rows(*rows):
    return [tuple(map(F, row)) for row in rows]


def assert_rejected(rows, di, dk):
    try:
        inverse(rows, F(di), F(dk))
    except ValueError:
        pass
    else:
        raise AssertionError("Incompatible endpoint data were accepted")


def main():
    rows = exact_rows((1, 0), (0, 1), (2, 3))
    zp, zq = F(3, 2), F(3, 4)
    gains = [F(2), F(5), F(11)]
    rp = rates(rows, zp, gains, F(17))
    rq = rates(rows, zq, gains, F(13))
    di, dk = tuple(rq[s]*rp[1]/(rp[s]*rq[1]) for s in (0, 2))
    assert (di, dk) == (F(2), F(17, 13))
    assert inverse(rows, di, dk) == (zp, zq)
    assert inverse(rows, 1/di, 1/dk) == (zq, zp)
    verify_rates(rows, rp, rq, zp, zq)
    assert inverse(rows, F(1), F(1)) is None
    assert_rejected(rows, 1, 2)

    # Opposite determinant signs (reference composition lies between others).
    opposite = exact_rows((3, 1), (1, 1), (1, 3))
    assert determinant(opposite[0], opposite[1])*determinant(opposite[2], opposite[1]) < 0
    assert inverse(opposite, *doubles(opposite, zp, zq)) == (zp, zq)

    # Pure/mixed R199 comparison: strict interval and both orientations.
    pure = exact_rows((0, 1), (1, 0), (1, 1))
    for pure_change in (F(2), F(1, 2)):
        mixed_change = (1+pure_change)/2
        recovered = inverse(pure, pure_change, mixed_change)
        assert recovered == (F(1), pure_change)
        assert_rejected(pure, pure_change, 1)
        assert_rejected(pure, pure_change, pure_change)
    assert inverse(pure, F(1), F(1)) is None
    assert_rejected(pure, 2, F(5, 2))
    assert_rejected(pure, F(1, 2), F(1, 4))
    assert_rejected(exact_rows((1, 0), (2, 0), (0, 1)), 1, 1)

    # Direct mass functions under the triangular shear. The pure-v row
    # remains unchanged despite the altered spatial ratio jet.
    s = sp.symbols("s", real=True)
    eps = sp.Rational(1, 2)
    lam, v = sp.Integer(1), sp.exp(s)
    new_lam, new_v = lam-eps*v, v
    for a, b in [(1, 0), (0, 1), (2, 3)]:
        assert sp.expand(a*new_lam+(b+eps*a)*new_v-(a*lam+b*v)) == 0
    transformed = sp.log(new_v/new_lam)
    old = sp.log(v/lam)
    assert (sp.diff(old, s).subs(s, 0), sp.diff(old, s, 2).subs(s, 0)) == (1, 0)
    assert (sp.diff(transformed, s).subs(s, 0), sp.diff(transformed, s, 2).subs(s, 0)) == (2, 2)
    print("PASS R217/F04–05 independent positive endpoint inversion, R199 limit and shear")


if __name__ == "__main__":
    main()
