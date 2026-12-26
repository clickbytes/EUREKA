#!/usr/bin/env python3
"""Exact convexity, maximum-gap, and calibration controls for R548."""
import sympy as sp


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def main():
    Y, k = sp.symbols("Y k", real=True, nonzero=True)
    f = sp.exp(Y / k)
    require(sp.diff(f, Y, 2) == sp.exp(Y / k) / k**2,
            "AS1 strict convexity for either sign of nonzero k")

    # AS2 chord construction and its sharp endpoint-mixture weights.
    A = sp.symbols("A", positive=True, real=True)
    q, p = sp.symbols("q p", real=True)
    G = A * ((1 - p) + p * sp.exp(q) - sp.exp(q * p))
    require(sp.simplify(G.subs(p, 0)) == 0 and sp.simplify(G.subs(p, 1)) == 0,
            "AS2 zero gap at fixed endpoint means")
    require(sp.diff(G, p, 2) == -A * q**2 * sp.exp(q * p),
            "AS3 strict concavity in mean fraction")
    pstar = sp.log((sp.exp(q) - 1) / q) / q
    require(sp.simplify(sp.diff(G, p).subs(p, pstar)) == 0,
            "AS3 interior maximizing mean")

    # AS4 exact continuous same-mean non-identifiability witness.
    T, a, mu, t = sp.symbols("T a mu t", positive=True, real=True)
    L = mu + a * (2 * t / T - 1)
    mean_L = sp.simplify(sp.integrate(L / T, (t, 0, T)))
    mean_exp = sp.simplify(sp.integrate(sp.exp(L) / T, (t, 0, T)))
    require(mean_L == mu, "AS4 equal log means")
    require(sp.simplify(mean_exp - sp.exp(mu) * (sp.exp(a) - sp.exp(-a)) / (2 * a)) == 0,
            "AS4 exact averaged scale")
    require(sp.series(sp.sinh(a) / a, a, 0, 6).removeO() == 1 + a**2 / 6 + a**4 / 120,
            "AS4 strict excess for nonzero real amplitude")

    # AS5 one-percent range, exact optimizer and finite reported arithmetic.
    q1 = sp.log(sp.Rational(101, 100))
    p1 = sp.log(sp.Rational(1, 100) / q1) / q1
    # Use the exact stationary identity exp(q*p*)=(exp(q)-1)/q=0.01/q.
    g1 = 1 + p1 / 100 - sp.Rational(1, 100) / q1
    require(sp.N(p1, 12) > sp.Rational(1, 2) and sp.N(p1, 12) < 1,
            "AS5 optimizing mean is interior")
    require(sp.N(g1, 12) > 0, "AS5 positive exact Jensen gap")
    shift = sp.symbols("shift", real=True)
    require(sp.simplify(sp.exp((Y + shift) / k) - sp.exp(Y / k) * sp.exp(shift / k)) == 0,
            "AS5 additive log offset scaling")

    signed = sp.symbols("signed", real=True, nonzero=True)
    require(sp.simplify(sp.sinh(-signed)/(-signed) - sp.sinh(signed)/signed) == 0,
            "AS4 ramp excess is even")
    for value in (q1, -q1):
        # The optimizer for the reversed endpoints has complementary weight.
        opt = sp.log((sp.exp(value)-1)/value)/value
        require(0 < sp.N(opt, 30) < 1, "AS3 signed one-percent range")
    relative = sp.N(g1*q1*100, 30)
    require(abs(relative-sp.Rational("0.000012376118492")) < sp.Rational(1,10**15),
            "AS5 relative gap at the absolute optimizer")
    print("R548 exact checks: PASS")
    print("AS1 exp(Y/k) strict convexity for nonzero signed calibration PASS")
    print("AS2 endpoint chord and mean-dependent bounds PASS")
    print("AS3 optimized mean formula and concavity PASS")
    print("AS4 continuous same-mean counterexample PASS")
    print("AS5 one-percent gap p* =", sp.N(p1, 16), "gap =", sp.N(g1, 16))
    print("Scope: analytical transfer controls only; no empirical convention inferred")


if __name__ == "__main__":
    main()
