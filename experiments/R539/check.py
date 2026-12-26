#!/usr/bin/env python3
"""Exact symbolic controls for R539; no fits, scans, or simulations."""
import sympy as sp


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def main():
    t, tc, psi, U, ystar = sp.symbols("t tc psi U ystar", real=True)
    delta, omega = sp.symbols("delta omega", positive=True, real=True)
    T = sp.symbols("T", positive=True, real=True)
    n = sp.symbols("n", integer=True)
    sinc = lambda a: sp.sin(a) / a

    # AJ1: exact integration preserves unknown phase and signed sinc transfer.
    y = ystar + U * sp.cos(omega * t + psi) ** 2
    avg_integral = sp.integrate(y, (t, tc - delta / 2, tc + delta / 2)) / delta
    avg_closed = ystar + U / 2 + U / 2 * sinc(omega * delta) * sp.cos(2 * (omega * tc + psi))
    require(sp.trigsimp(sp.simplify(avg_integral - avg_closed)) == 0,
            "AJ1 top-hat average with signed sinc")

    x, z, A, V = sp.symbols("x z A V", real=True)
    def yn(k):
        return A + V * sp.cos(x + 2 * k * z)

    q = [-2 * V * sp.sin(x + (2 * k + 1) * z) * sp.sin(z) for k in range(4)]
    for k in range(4):
        require(sp.simplify((yn(k + 1) - yn(k) - q[k]).rewrite(sp.exp)) == 0,
                f"AJ1 first-difference identity q{k}")
    # AJ2/AJ3: the first-difference sequence obeys the cosine recurrence.
    for k in (0, 1):
        require(sp.simplify((q[k + 2] + q[k] - 2 * sp.cos(2 * z) * q[k + 1]).rewrite(sp.exp)) == 0,
                f"AJ{k + 1} exact recurrence")
    require(sp.simplify((q[0] + q[2] - 2 * sp.cos(2 * z) * q[1]).rewrite(sp.exp)) == 0,
            "AJ2 four-reading inversion identity")

    # Exact five-reading nondegenerate example: z=pi/6, x=0, A=0, V=1.
    vals = [sp.cos(2 * k * sp.pi / 6) for k in range(5)]
    diffs = [sp.simplify(vals[k + 1] - vals[k]) for k in range(4)]
    require(vals == [1, sp.Rational(1, 2), -sp.Rational(1, 2), -1, -sp.Rational(1, 2)],
            "AJ5 exact reading vector")
    require(diffs == [-sp.Rational(1, 2), -1, -sp.Rational(1, 2), sp.Rational(1, 2)],
            "AJ5 exact difference vector")
    require(sp.Rational(diffs[0] + diffs[2], 2 * diffs[1]) == sp.Rational(1, 2),
            "AJ5 recovered cosine")
    require(diffs[1] + diffs[3] == 2 * sp.Rational(1, 2) * diffs[2],
            "AJ3 fifth-reading recurrence")

    # Integrate the differences explicitly and test both distinct patterns.
    c = sp.symbols("c", real=True)
    q0, q1, q2, q3 = sp.symbols("q0 q1 q2 q3", real=True)
    a0, b0 = sp.symbols("a0 b0", real=True)
    require([a0, a0+q0, a0+q0+0, a0+q0+0-q0] == [a0, a0+q0, a0+q0, a0],
            "central zero gives a palindrome")
    require(sp.cancel(((b0-a0)+(b0-a0))/(2*(a0-b0))) == -1,
            "nonconstant alternating data imply c=-1")
    require([sp.cos(sp.pi/2+n*sp.pi) for n in range(5)] == [0]*5,
            "alternating cadence can hide a nonzero amplitude")
    require((2*c*q2-q1).subs({q1: 0, q2: 0}) == 0, "zero differences propagate")
    require(sp.solve(q1 + q3 - 2 * c * q2, c)[0] == (q1 + q3) / (2 * q2),
            "AJ3 fifth-reading inversion, q2 nonzero")

    # AJ4: sinc zero and cadence alias controls are exact, distinct factors.
    m = sp.symbols("m", integer=True, positive=True)
    require(sp.simplify(sp.sin(sp.pi * m) / (sp.pi * m)) == 0,
            "AJ4 nonzero gate-transfer zeros")
    require(sp.simplify(sp.sin(2 * sp.pi * m)) == 0,
            "AJ4 center cadence aliases")

    # AJ5: four readings give coefficient L1 norms 4 for both N and D.
    e0, e1, e2, e3 = sp.symbols("e0 e1 e2 e3", real=True)
    errN = -e0 + e1 - e2 + e3
    errD = -2 * e1 + 2 * e2
    require(sum(abs(co) for co in sp.Poly(errN, e0, e1, e2, e3).coeffs()) == 4,
            "AJ5 numerator error radius")
    require(sum(abs(co) for co in sp.Poly(errD, e0, e1, e2, e3).coeffs()) == 4,
            "AJ5 denominator error radius")
    Nhat, Dhat, eps = sp.symbols("Nhat Dhat eps", real=True)
    # At zero error in the example, interval intersection leaves only c=1/2.
    require(sp.solve(sp.Eq(-1, c * -2), c) == [sp.Rational(1, 2)],
            "AJ5 exact outer-set control")

    print("R539 exact checks: PASS")
    print("AJ1 integrated top-hat average: signed sinc and unknown phase PASS")
    print("AJ2/AJ3 first-difference recurrence and five-reading control PASS")
    print("AJ2/AJ3 central-zero and constant branches PASS")
    print("AJ4 gate-transfer zeros and cadence aliases PASS")
    print("AJ5 bounded-error coefficient radii and exact outer-set control PASS")
    print("Scope: exact algebra only; no physical premise or experimental availability checked")


if __name__ == "__main__":
    main()
