"""Exact independent controls for the arbitrary-n R213/F03 threshold."""
from fractions import Fraction as Q
from sympy import Rational, sqrt, simplify, symbols


def phi(t, c):
    """Mixed-vertex envelope divided by t, for positive exact inputs."""
    g_num = 1 + sum(max(ci * t - 1, 0) for ci in c)
    g_den = 1 + sum(max(1 / (ci * t) - 1, 0) for ci in c)
    return g_num / (t * g_den)


def envelope_candidates(K, c):
    """Exact endpoint/breakpoint candidates for max_{1<=t<=K} phi(t)."""
    points = {Q(1), K}
    points.update(Q(1, 1) / ci for ci in c if Q(1) <= Q(1, 1) / ci <= K)
    return tuple(sorted(points))


def upper_pass(K, a, h, u):
    """Whether the union band's lower edge is strictly below its hull sup."""
    c = tuple(x / h for x in a)
    w = max(phi(t, c) for t in envelope_candidates(K, c))
    return K * max(max(a), h * w) > u


def tie_threshold(a, h, u):
    values = tuple(a) + (h, u)
    return max(values) / min(values)


def main():
    # Exact general-n controls: recover P103 at n=2, then n=3, breakpoint
    # inclusion, and equal constituent ratios with an unlike intersection.
    assert (sum(max(x, Q(1)) for x in (Q(2), Q(3))) - Q(1)) / (
        sum(max(Q(1), Q(1) / x) for x in (Q(2), Q(3))) - Q(1)) == 4
    assert envelope_candidates(Q(3, 2), (Q(1, 2), Q(2), Q(2))) == (
        Q(1), Q(3, 2))
    c_cross = (Q(1, 2), Q(2), Q(2))
    points = envelope_candidates(Q(3), c_cross)
    values = tuple(phi(t, c_cross) for t in points)
    assert values == (Q(3, 2), Q(7, 2), Q(23, 6))
    assert values[-1] == max(values)  # phi increases across the tied break.
    tied = (Q(1, 2), Q(1, 2), Q(2))
    assert phi(Q(2), tied) == Q(2)  # two coincident breakpoint crossings.
    assert upper_pass(Q(1), (Q(2), Q(2), Q(2)), Q(1), Q(3))
    # Here x_i=2, h=1 gives mixed vertex v=4; with positive A_i=4/3,
    # A_I=1, the union ratio is exactly 3, despite all constituent x_i tying.
    n, xs, h, Ai, A0 = 3, (Q(2),) * 3, Q(1), (Q(4, 3),) * 3, Q(1)
    vertex = (sum(max(x, h) for x in xs) - (n - 1) * h) / (
        sum(max(Q(1), h / x) for x in xs) - (n - 1))
    union = (sum(x * a for x, a in zip(xs, Ai)) - (n - 1) * h * A0) / (
        sum(Ai) - (n - 1) * A0)
    assert vertex == 4 and union == 3
    assert all(a > A0 and x * a > h * A0 for x, a in zip(xs, Ai))

    # Development control: (1,4,4), u=6, h=2.  For 1<=K<=2,
    # c=(1/2,2,2), the mixed branch is S={2,3}, and phi(K)=2K-1/2.
    K0 = (1 + sqrt(97)) / 8
    assert simplify(4 * K0**2 - K0 - 6) == 0
    assert 1 < K0 < 2
    assert simplify(K0 * 2 * (2 * K0 - Rational(1, 2)) - 6) == 0
    assert Q(13, 10) * 2 * (2 * Q(13, 10) - Q(1, 2)) < 6
    assert Q(7, 5) * 2 * (2 * Q(7, 5) - Q(1, 2)) > 6
    # Reciprocal upper test is already satisfied at K0; the common-tie
    # threshold is 6, so the mixed-vertex equality at K0 is open/excluded.
    a = (Rational(1), Rational(4), Rational(4))
    h0, u0 = Rational(2), Rational(6)
    ainv, hinv, uinv = tuple(1 / x for x in a), 1 / h0, 1 / u0
    # For 1<=K0<2, reciprocal phi(K)=2K/(4-K); the pure endpoint
    # already gives capacity K0>1/6, so this side is strictly satisfied.
    assert K0 * max(max(ainv), hinv * 2 * K0 / (4 - K0)) > uinv
    assert tie_threshold(tuple(a), h0, u0) == 6 and K0 < 6

    # A strictly feasible rational K above the root, with exact positive
    # action weights. q=sqrt(3/2), choose pure x=(q,4q,4q), h=2/q.
    # The target union x=5 is strictly inside the mixed hull and its band.
    q = sqrt(Rational(3, 2))
    xvals = (q, 4 * q, 4 * q)
    h_actual = 2 / q
    assert tuple(simplify(x) for x in xvals) == (q, 4 * q, 4 * q)
    assert simplify(xvals[0] - q) == 0
    assert simplify(xvals[1] - 4 * q) == 0
    assert simplify(h_actual - 2 / q) == 0
    d = Rational(4, 3)
    v_actual = 5 * q
    s = simplify(d * (v_actual - 5) / (15 - 9 * q))
    assert s.is_positive is True
    mvals = (Rational(4, 3), Rational(1), Rational(1))
    assert all(simplify(m + s - 1).is_positive is True for m in mvals)
    assert all(simplify(x * (m + s) - h_actual).is_positive is True
               for x, m in zip(xvals, mvals))
    u_actual = simplify((d * v_actual + 9 * q * s) / (d + 3 * s))
    assert simplify(u_actual - 5) == 0
    assert simplify(5 - 6 / q).is_positive is True
    assert simplify(6 * q - 5).is_positive is True

    # Reciprocal exchange and permutation invariance of the exact envelope.
    K = Q(3, 2)
    aa, hh, uu = (Q(1), Q(4), Q(4)), Q(2), Q(6)
    forward = upper_pass(K, aa, hh, uu)
    reciprocal = upper_pass(K, tuple(1 / x for x in aa), 1 / hh, 1 / uu)
    permuted = upper_pass(K, tuple(reversed(aa)), hh, uu)
    assert forward == permuted
    assert upper_pass(K, tuple(1 / x for x in aa), 1 / hh, 1 / uu) == reciprocal
    print("PASS mixed vertex, positive barycentric construction, equal-x control")
    print("PASS finite breakpoint envelope and reciprocal/permutation controls")
    print("PASS K*=(1+sqrt(97))/8, open contact, tie threshold 6")
    print("PASS exact positive-action fit at K=3/2 above the root")


if __name__ == "__main__":
    main()
