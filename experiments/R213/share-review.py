"""Exact rational controls for R213/F04 common-share union bounds."""
from fractions import Fraction as Q
from itertools import product


def c_star(xs, r):
    """Solve sum(max(r,c/x_i))=1+(n-1)r exactly by active set."""
    xs = tuple(map(Q, xs))
    n = len(xs)
    if n < 2 or any(x <= 0 for x in xs) or not 0 < r < 1:
        raise ValueError("need n>=2, x_i>0 and 0<r<1")
    ordered = sorted(xs)
    for k in range(1, n + 1):
        c = (1 + (k - 1) * r) / sum((1 / x for x in ordered[:k]), Q(0))
        if c >= r * ordered[k - 1] and (k == n or c <= r * ordered[k]):
            return c
    raise AssertionError("no active set")


def share_bounds(xs, r):
    xs = tuple(map(Q, xs))
    c = c_star(xs, r)
    lower = sum((max(r * x, c) for x in xs), Q(0)) - (len(xs) - 1) * c
    upper = r * sum(xs, Q(0)) + (1 - r) * max(xs)
    return lower, upper, c


def realized_u(xs, r, weights, h):
    """Union ratio from normalized corrected A weights and intersection h."""
    return (sum((x * w for x, w in zip(xs, weights)), Q(0))
            - (len(xs) - 1) * r * h)


def test_two_window_reduction():
    for a, b, r in product((Q(1, 2), Q(1), Q(2), Q(4)), repeat=3):
        if not 0 < r < 1:
            continue
        lo, hi, _ = share_bounds((a, b), r)
        aa, bb = sorted((a, b))
        assert lo == max(r * bb, (1 + r) * aa * bb / (aa + bb))
        assert hi == bb + r * aa


def test_exact_n3_and_nonmonotonicity():
    r = Q(1, 10)
    xs0 = (Q(1, 2), Q(8), Q(8))
    xs1 = (Q(1), Q(8), Q(8))
    lo0, hi0, c0 = share_bounds(xs0, r)
    lo1, hi1, c1 = share_bounds(xs1, r)
    assert (c0, lo0, hi0) == (Q(1, 2), Q(11, 10), Q(177, 20))
    assert (c1, lo1, hi1) == (Q(24, 25), Q(24, 25), Q(89, 10))
    assert lo1 < lo0  # increasing x1 lowered the lower union endpoint

    # Positive exact witnesses at u=2 for both ratio vectors.
    for xs, weights, h in (
        (xs0, (Q(9, 10), Q(3, 20), Q(3, 20)), Q(17, 4)),
        (xs1, (Q(24, 25), Q(3, 25), Q(3, 25)), Q(22, 5)),
    ):
        assert sum(weights, Q(0)) == 1 + 2 * r
        assert min(weights) > r
        assert r * h < min(x * w for x, w in zip(xs, weights))
        assert realized_u(xs, r, weights, h) == 2

    # Exact upper-supremum approach, never an attained upper endpoint because h>0.
    weights = (Q(101, 1000), Q(101, 1000), Q(998, 1000))
    h = Q(1, 1000)
    u = realized_u(xs0, r, weights, h)
    assert sum(weights, Q(0)) == 1 + 2 * r
    assert min(weights) > r
    assert 0 < r * h < min(x * w for x, w in zip(xs0, weights))
    assert u == Q(88423, 10000)
    assert u < hi0 and hi0 - u == Q(77, 10000)


def main():
    test_two_window_reduction()
    test_exact_n3_and_nonmonotonicity()
    print("PASS exact n=2 reduction and n=3 fixed-share bounds")
    print("PASS non-monotone lower endpoint: 11/10 to 24/25")
    print("PASS positive interior and upper-supremum controls")


if __name__ == "__main__":
    main()
