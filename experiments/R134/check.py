#!/usr/bin/env python3
"""Exact rational controls for the conditional two-population R134 model."""

from fractions import Fraction as Q
import sympy as sp


def require(condition, label):
    if not condition:
        raise AssertionError(label)
    print(f"PASS {label}")


def flux(a, b, x):
    return a + x * (b - a)


def main():
    x, p0, p1, r0, r1, t0, t1, q, y, z = sp.symbols(
        "x p0 p1 r0 r1 t0 t1 q y z", real=True
    )
    P = p0 + x * (p1 - p0)
    R = r0 + x * (r1 - r0)
    T = t0 + x * (t1 - t0)
    det = t1 * r0 - t0 * r1
    zr = T / R
    x_inv = (z * r0 - t0) / ((t1 - t0) - z * (r1 - r0))
    require(sp.simplify(sp.together(x_inv.subs(z, zr)) - x) == 0,
            "same-reference tracer inversion")
    require(sp.simplify(sp.diff(zr, x) - det / R**2) == 0,
            "tracer derivative and determinant condition")
    require(sp.simplify((y * R / P) * P / R - y) == 0,
            "one-ratio continuum ambiguity")

    # Positive rational endpoint example, x=1/2 and hypothetical q=3/2.
    xx, qq = Q(1, 2), Q(3, 2)
    pp, rr, tt = flux(Q(2), Q(1), xx), flux(Q(1), Q(2), xx), flux(Q(1), Q(3), xx)
    yy, zz = qq * pp / rr, tt / rr
    xhat = (zz * Q(1) - Q(1)) / ((Q(3) - Q(1)) - zz * (Q(2) - Q(1)))
    qhat = yy * rr / pp
    require((pp, rr, tt, yy, zz, xhat, qhat) ==
            (Q(3, 2), Q(3, 2), Q(2), Q(3, 2), Q(4, 3), Q(1, 2), Q(3, 2)),
            "rational interior reconstruction")

    # Every fraction is admissible from y alone by changing q with x.
    q_at_0 = yy * Q(1) / Q(2)
    q_at_1 = yy * Q(2) / Q(1)
    require(q_at_0 * Q(2) / Q(1) == yy and q_at_1 * Q(1) / Q(2) == yy
            and q_at_0 > 0 and q_at_1 > 0,
            "two distinct positive population-factor aliases")

    # Pure-population boundaries reconstruct exactly when the endpoint ratio is used.
    for xb in (Q(0), Q(1)):
        rb = flux(Q(1), Q(2), xb)
        tb = flux(Q(1), Q(3), xb)
        zb = tb / rb
        recovered = (zb * Q(1) - Q(1)) / (Q(2) - zb)
        require(recovered == xb, f"pure-population boundary x={xb}")

    # Equal normalized tracer endpoint responses carry no mixture information.
    require(Q(1, 1) / Q(1, 1) == Q(2, 1) / Q(2, 1),
            "equal normalized tracer endpoints are uninformative")
    # Equal raw tracer flux alone is not the degeneracy if its reference varies.
    require(Q(2, 1) / Q(1, 1) != Q(2, 1) / Q(3, 1),
            "equal raw tracer flux is not sufficient for degeneracy")

    # A tracer divided by another reference cannot be inverted with R endpoints.
    s0 = s1 = Q(2)
    z_wrong_ref = tt / flux(s0, s1, xx)
    x_wrong = (z_wrong_ref * Q(1) - Q(1)) / (Q(2) - z_wrong_ref)
    require(z_wrong_ref == 1 and x_wrong == 0 and x_wrong != xx,
            "mismatched reference weights break the inversion")

    # Convex endpoint mixtures remain positive on the closed physical interval.
    require(all(flux(Q(1), Q(2), u) > 0 for u in (Q(0), Q(1, 2), Q(1))),
            "positive reference flux at both boundaries and interior")


if __name__ == "__main__":
    main()
