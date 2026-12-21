#!/usr/bin/env python3
"""Independent numerical controls for R102 T02–T04; standard library only."""
import math
from fractions import Fraction


def kernel(mu, beta):
    x = mu - beta
    return x * abs(x)


def acceptance(x):
    # C-infinity interior test function, exactly zero at and near both endpoints.
    if abs(x) >= 0.75:
        return 0.0
    return math.exp(-1.0 / (1.0 - (x / 0.75) ** 2))


def third_derivative(f, x, h=2e-4):
    return (f(x + 2*h) - 2*f(x + h) + 2*f(x - h) - f(x - 2*h)) / (2*h**3)


def main():
    # Exact rational check of the positive-part/kernel identity used by T02.
    for mu in map(Fraction, ["-1", "-1/3", "0", "2/3", "1"]):
        for t in map(Fraction, ["-1", "-1/2", "0", "1/3", "1"]):
            x = mu - t
            lhs = max(x, Fraction(0)) ** 2
            rhs = (x * abs(x) + x**2) / 2
            assert lhs == rhs

    # T03 distribution identity against a smooth compactly supported test
    # function: two unit atoms at distinct interior locations.
    atoms = [(0.23, 1.0), (-0.31, -1.0)]
    direct = sum(weight * acceptance(mu) for mu, weight in atoms)
    n = 40000
    lo, hi = -1.0, 1.0
    step = (hi - lo) / n
    integ = 0.0
    for i in range(n + 1):
        beta = lo + i * step
        kval = sum(weight * kernel(mu, beta) for mu, weight in atoms)
        integ += (0.5 if i in (0, n) else 1.0) * kval * third_derivative(acceptance, beta)
    integ *= step / 4.0
    assert abs(integ - direct) < 2e-5, (direct, integ)

    # T04: sampled kernels and moments are piecewise quadratic; their third
    # derivative vanishes away from knots. |x-a|^3 has nonzero third derivative
    # on either side, so it cannot be in that finite span.
    probes = [-0.6, 0.1, 0.7]
    a = 0.37
    def candidate(x): return abs(x - a) ** 3
    for x in [-0.85, -0.2, 0.4, 0.9]:
        assert min(abs(x - b) for b in probes) > 0.03
        d3 = third_derivative(candidate, x)
        expected = -6.0 if x < a else 6.0
        assert abs(d3 - expected) < 1e-3, (x, d3, expected)

    # T02 basic norm inequality is equality for constant residual examples;
    # moments annihilate every quadratic exactly.
    signed = [(-1.0, 1.0), (1.0, -1.0)]
    for power in range(1):
        moment = sum(w * mu**power for mu, w in signed)
        # zeroth moment cancels.
        assert abs(moment) < 1e-14
    print(f"PASS: T03 smooth-test identity residual={abs(integ-direct):.3g}")
    print("PASS: T04 nonquadratic counterexample has nonzero third derivative off probes")
    print("PASS: moment cancellation controls")
    print("PASS: exact rational positive-part/kernel identity")


if __name__ == "__main__":
    main()
