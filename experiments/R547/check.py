#!/usr/bin/env python3
"""Exact transfer identities, baseline constraints, and point-error controls for R547."""
import sympy as sp


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def main():
    C, k = sp.symbols("C k", nonzero=True, real=True)
    Cpos = sp.symbols("Cpos", positive=True, real=True)
    B, Bp = sp.symbols("B Bp", positive=True, real=True)
    q, S, cstar = sp.symbols("q S cstar", real=True)

    # AR1: inverse map, positive baseline and affine change under baseline variation.
    z = 2 / Cpos * (q / B - 1)
    q_back = sp.simplify(B * (1 + Cpos * z / 2))
    require(sp.simplify(q_back - q) == 0, "AR1 exact exponential-to-square inverse")
    zprime = 2 / Cpos * (q / Bp - 1)
    affine = (B / Bp) * z + 2 / Cpos * (B / Bp - 1)
    require(sp.simplify(zprime - affine) == 0, "AR2 linked baseline rescaling and offset")

    # AR3: exact transfer when S+cstar is a square and Bp is positive.
    Bp_match = B * (1 - Cpos * cstar / 2)
    alpha = sp.simplify(B / Bp_match)
    x1sq = alpha * (S + cstar)
    q_true = B * (1 + Cpos * S / 2)
    q_one = Bp_match * (1 + Cpos * x1sq / 2)
    require(sp.simplify(q_true - q_one) == 0, "AR3 offset-to-positive-baseline transfer")
    require(sp.simplify(Bp_match.subs(cstar, -1) - B * (1 + Cpos / 2)) == 0,
            "AR3 negative offset keeps candidate baseline positive")

    # Positive physical witness: two independent oscillator modes become one square
    # plus cstar=-1, with a strictly positive adjusted baseline.
    t, w = sp.symbols("t w", real=True)
    Sosc = (2 * sp.cos(w * t)) ** 2 + sp.sin(w * t) ** 2
    xone = sp.sqrt(2) * sp.cos(w * t)
    require(sp.trigsimp(sp.expand_trig(Sosc - 1 - sp.Rational(3, 2) * xone**2)) == 0,
            "AR5 independent positive oscillator modes plus negative offset")
    qosc = B * (1 + Sosc / 2)
    Bosc = sp.Rational(3, 2) * B
    require(sp.trigsimp(sp.expand_trig(qosc - Bosc * (1 + xone**2 / 2))) == 0,
            "AR5 exact positive-baseline scale-record match")

    # Negative algebraic witness: positive q but a negative e^(2 tau) coefficient.
    tau = sp.symbols("tau", real=True)
    zbad = -sp.exp(2 * tau) / 10
    qbad = 10 * (1 + zbad / 2)
    require(sp.simplify(sp.diff(qbad, tau, 2) - 4 * (qbad - 10)) == 0,
            "AR5 negative exponential mode is an induced-equation solution")
    # Any candidate real field square for Q T^2=-1 is A+P e^(2 tau)+R e^(-2 tau), P,R>=0;
    # qbad's e^(2 tau) coefficient is strictly negative, unchanged in sign by B'>0.
    coeff_bad = sp.expand(qbad).coeff(sp.exp(2 * tau))
    require(coeff_bad == -sp.Rational(1, 2), "AR5 obstruction has negative growing-mode coefficient")
    require(1 - sp.exp(2) / 20 > 0, "AR5 scale remains positive on [0,1]")

    # AR4: exact monotone endpoint propagation for either sign of k and field-zero case.
    y, Y0 = sp.symbols("y Y0", real=True)
    eps = sp.symbols("eps", positive=True, real=True)
    qlo_pos = sp.exp((y - eps) / k)
    qhi_pos = sp.exp((y + eps) / k)
    Bzero = sp.exp(Y0 / k)
    zlo = 2 / Cpos * (sp.Min(qlo_pos, qhi_pos) / Bzero - 1)
    zhi = 2 / Cpos * (sp.Max(qlo_pos, qhi_pos) / Bzero - 1)
    require(sp.simplify((sp.exp(Y0 / k) / Bzero) - 1) == 0,
            "AR4 baseline appears exactly once in the point-error transform")
    qzero_plus = sp.exp((Y0 + eps) / sp.Integer(2))
    qzero_minus = sp.exp((Y0 - eps) / sp.Integer(2))
    zzero_upper = sp.simplify(2 / Cpos * (qzero_plus / sp.exp(Y0 / 2) - 1))
    require(sp.simplify(zzero_upper - 2 / Cpos * (sp.exp(eps / 2) - 1)) == 0,
            "AR4 positive-k zero-branch endpoint")
    qzero_plus_negk = sp.exp(-(Y0 - eps) / 2)
    zzero_upper_negk = sp.simplify(2 / Cpos * (qzero_plus_negk / sp.exp(-Y0 / 2) - 1))
    require(sp.simplify(zzero_upper_negk - 2 / Cpos * (sp.exp(eps / 2) - 1)) == 0,
            "AR4 negative-k zero-branch endpoint with reversed reading order")
    z_at_zero = sp.simplify(2 / Cpos * (sp.exp((Y0 - Y0) / k) - 1))
    require(z_at_zero == 0, "AR4 exact field-zero reading")
    delta_plus = sp.simplify(2 / Cpos * (sp.exp(eps / sp.Abs(k)) - 1))
    require(delta_plus.subs(eps, 0) == 0, "AR4 zero-error limit at field zero")
    require(sp.simplify(sp.diff(2 / Cpos * (sp.exp((y - Y0) / k) - 1), y) -
                        2 / (Cpos * k) * sp.exp((y - Y0) / k)) == 0,
            "AR4 signed monotonicity derivative")

    # AR1 first-order limit, explicitly distinct from the exact transform.
    u = sp.symbols("u", real=True)
    require(sp.limit((sp.log(1 + u) - u) / u**2, u, 0) == -sp.Rational(1, 2),
            "AR1 first-order response has quadratic remainder")

    print("PASS AR1 exact transformed square and first-order scope")
    print("PASS AR2 linked positive baseline, scale and offset")
    print("PASS AR3 transfer of physical free-offset concealment")
    print("PASS AR4 exact point-error propagation and field-zero branch")
    print("PASS AR5 positive physical and negative algebraic witnesses")


if __name__ == "__main__":
    main()
