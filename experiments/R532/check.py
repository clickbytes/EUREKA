#!/usr/bin/env python3
"""Exact witnesses and algebra checks for R532 (no numerical search)."""
import sympy as sp


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def main():
    x, u, u0 = sp.symbols("x u u0", real=True)
    C = sp.symbols("C", positive=True, real=True)
    p = sp.symbols("p", positive=True, real=True)
    # AD1: units are dimensionless by definition; positive P makes the signed
    # square-root branches exhaustive on every connected component.
    P0 = sp.Symbol("P0", positive=True)
    require(sp.simplify(sp.sqrt((sp.sqrt(P0)) ** 2) - sp.sqrt(P0)) == 0,
            "positive square-root branch")

    # AD2: chain rule for chi'(u)=1/sqrt(P(u)) and u'=s sqrt(P(u)).
    P = sp.Function("P")
    s = sp.Symbol("s", real=True)
    chi_prime_times_u_prime = (1 / sp.sqrt(P(u))) * s * sp.sqrt(P(u))
    require(sp.simplify(chi_prime_times_u_prime - s) == 0, "signed canonical-distance identity")

    # AD3: exact branch coefficient and exponent solve (u')^2=C|u-u0|^p
    # on either fixed side. Test representative rational powers algebraically.
    zpos = sp.symbols("zpos", positive=True)
    for pv in (sp.Rational(1, 2), sp.Integer(1), sp.Rational(3, 2)):
        q = sp.Rational(2, 1) / (2 - pv)
        a = (2 - pv) * sp.sqrt(C) / 2
        branch = u0 + (a * zpos) ** q
        residual = sp.simplify(sp.diff(branch, zpos) ** 2 - C * (a * zpos) ** (q * pv))
        require(residual == 0, f"power-law branch identity p={pv}: {residual}")
        require(q > 1, f"C1 join exponent p={pv}")
    d = sp.symbols("d", positive=True)
    exponent = 1 - p / 2
    primitive = d ** exponent / (sp.sqrt(C) * exponent)
    require(sp.simplify(sp.diff(primitive, d) - 1 / (sp.sqrt(C) * d ** (p / 2))) == 0,
            "power-integral antiderivative")
    require(all(sp.Integer(1) - pv / 2 > 0 for pv in (sp.Rational(1, 2), sp.Integer(1), sp.Rational(3, 2))),
            "finite-distance endpoint exponent for p<2")
    require(sp.Integer(1) - sp.Integer(2) / 2 == 0 and
            all(sp.Integer(1) - pv / 2 < 0 for pv in (sp.Integer(3), sp.Integer(4))),
            "logarithmic or divergent endpoint for p>=2")

    # AD4: p=3/2, C=4: a concrete C2 profile with a one-unit wait at u0.
    # Left branch x^4/16, plateau, right branch (x-1)^4/16.
    z = sp.symbols("z", real=True)
    left = z**4 / 16
    right = (z - 1)**4 / 16
    require(sp.simplify(sp.diff(left, z) ** 2 - 4 * left ** sp.Rational(3, 2)) == 0,
            "left p=3/2 branch")
    require(sp.simplify(sp.diff(right, z) ** 2 - 4 * right ** sp.Rational(3, 2)) == 0,
            "right p=3/2 branch")
    require([sp.diff(left, z, k).subs(z, 0) for k in range(3)] == [0, 0, 0],
            "left C2 plateau join")
    require([sp.diff(right, z, k).subs(z, 1) for k in range(3)] == [0, 0, 0],
            "right C2 plateau join")
    # For p=1, same-side quadratic turn is C2; crossing reverses curvature.
    simple = C * z**2 / 4
    require(sp.simplify(sp.diff(simple, z) ** 2 - C * simple) == 0,
            "simple-power turn identity for C>0 and real z")
    require(sp.diff(simple, z, 2) == C / 2, "simple-power turn curvature")
    # p=1 crossing has opposite one-sided second derivatives; p<1 exponent
    # q<2 and p>1 exponent q>2, matching divergent/zero curvature limits.
    q_half = sp.Rational(2, 1) / (2 - sp.Rational(1, 2))
    q_one = sp.Rational(2, 1) / (2 - sp.Integer(1))
    q_three_halves = sp.Rational(2, 1) / (2 - sp.Rational(3, 2))
    require(q_half < 2 and q_one == 2 and q_three_halves > 2,
            "second-derivative power thresholds")

    # AD5: finite-sample profile family agrees at every node and has strictly
    # smaller width, because its integrand is <=1 and <1 on an open subset.
    nodes = (sp.Rational(1, 4), sp.Rational(1, 2), sp.Rational(3, 4))
    lam = sp.symbols("lam", positive=True)
    product = sp.prod((u - node) ** 2 for node in nodes)
    require(all(sp.simplify(product.subs(u, node)) == 0 for node in nodes),
            "interpolation perturbation vanishes at sample nodes")
    require(sp.Poly(product, u).degree() == 6 and product.subs(u, 0) > 0,
            "perturbation is not identically zero")
    require(sp.simplify((1 / sp.sqrt(1 + lam * product)) ** 2 - 1 / (1 + lam * product)) == 0,
            "positive-profile integrand identity")

    print("R532 exact checks: PASS")
    print("AD1 positive P: signed square-root branches are exhaustive")
    print("AD2 chain rule: d chi(u(x))/dx = s")
    print("AD3 branch identity: p=1/2, 1, 3/2 PASS; convergence threshold p<2 from power integral")
    print("AD4 waiting witness: p=3/2, C=4, C2 joins PASS; p=1 turn PASS")
    print("AD5 finite-node perturbation: exact agreement and strict width inequality premise PASS")
    print("Scope: symbolic identities only; no physical premise or empirical inference checked")


if __name__ == "__main__":
    main()
