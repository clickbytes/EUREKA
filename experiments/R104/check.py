#!/usr/bin/env python3
"""Independent numerical controls for R104 identities and counterexample."""
import math


def k(beta):
    return math.cosh(beta) ** 2


def main():
    # T01 upper envelope and lower envelope controls for a known quadratic dual.
    a, Z, eps = 0.7, 2.0, 0.01
    grid = [-1.0, -0.5, 0.0, 0.5, 1.0]
    g = lambda b: -a * b * b
    h = max(b-a0 for b, a0 in zip(grid[1:], grid[:-1]))
    r = h / 2
    for z in [-Z, -0.25, 0, 1.0, Z]:
        exact = max(b*z+g(b) for b in [-1+i/1000 for i in range(2001)])
        lower = max(b*z+g(b)-eps for b in grid)
        upper = max(b*z+g(b)+eps+2*Z*r for b in grid)
        assert lower <= exact + 1e-12 and upper >= exact - 1e-12

    # T03 even concave perturbation, same samples, different between samples.
    S = [-0.5, 0.0, 0.5]
    P = lambda b: b*b*math.prod((b*b-s*s)**2 for s in S)
    # Polynomial P'' evaluated by central differences; choose conservative eta.
    eta = 1e-4
    def g0(b): return 1-b*b
    def g1(b): return g0(b)-eta*P(b)
    for b in S:
        assert abs(g0(b)-g1(b)) < 1e-15
    assert abs(g0(0.25)-g1(0.25)) > 1e-18
    assert g0(0) == g1(0) == 1.0
    for i in range(1, 200):
        b = -1 + 2*i/200
        hfd = 1e-4
        d2 = (g1(b+hfd)-2*g1(b)+g1(b-hfd))/hfd**2
        assert d2 < 0

    # T04 exact secant inequalities and T05 root/logcosh gap.
    b1, b2 = 0.2, 0.7
    sec = -(g0(b2)-g0(b1))/(b2-b1)
    z1, z2 = 2*b1, 2*b2
    assert z1 <= sec <= z2
    contrast = math.log(math.cosh(1.0)) - (math.sqrt(2)-1)
    assert contrast > 0 and abs(contrast-0.0196) < 0.001
    print("PASS T01 finite envelope controls")
    print("PASS T03 concave even equal-sample counterexample")
    print("PASS T04 secant and T05 model discrimination")


if __name__ == "__main__":
    main()
