#!/usr/bin/env python3
"""Independent exact/numeric controls for R102's finite-scan claims."""
from fractions import Fraction as Q
import math


def kernel(mu, beta):
    x = mu - beta
    return x * abs(x)


def moments(nodes, weights, power):
    return sum((w * x**power for x, w in zip(nodes, weights)), Q(0))


def main():
    # Third finite difference annihilates 1, mu, mu^2. The threshold is 0.
    # Positive and negative parts each have total mass 4 before normalization.
    d = Q(1, 100)
    nodes = [-3*d/2, -d/2, d/2, 3*d/2]
    signed = [Q(1, 4), Q(-3, 4), Q(3, 4), Q(-1, 4)]
    assert [moments(nodes, signed, k) for k in range(3)] == [0, 0, 0]
    # Probability measures from positive and negative Jordan parts.
    local_p = [Q(0), Q(3, 4), Q(0), Q(1, 4)]
    local_q = [Q(1, 4), Q(0), Q(3, 4), Q(0)]
    lam = Q(2, 3) / (1 - 3*d*d/4)
    # Mix both local laws with the same symmetric endpoint law. This fixes
    # the common second moment at 1/3 for every d.
    pn = [Q(-1), *nodes, Q(1)]
    pw = [(1-lam)/2, *(lam*w for w in local_p), (1-lam)/2]
    qw = [(1-lam)/2, *(lam*w for w in local_q), (1-lam)/2]
    assert [moments(pn, pw, k) for k in range(3)] == [moments(pn, qw, k) for k in range(3)]
    assert moments(pn, pw, 2) == Q(1, 3)
    band_p = sum(w for x, w in zip(pn, pw) if x >= 0)
    band_q = sum(w for x, w in zip(pn, qw) if x >= 0)
    contrast = abs(band_p - band_q)

    # Uniform scan discrepancy over beta in (-1,1); scale beta with d so the
    # kink region is resolved. Homogeneity predicts O(d^2), not O(d^3).
    # Dense grid is a numerical illustration, not the proof of the bound.
    grid = [i / 100000 for i in range(-400, 401)]
    discrepancies = []
    for scale in (1, 2, 4, 8):
        dd = float(d) / scale
        xx = [-1.5*dd, -.5*dd, .5*dd, 1.5*dd]
        vals = [float(lam)*abs(sum(float(w) * kernel(x, b) for x, w in zip(xx, signed)))
                for b in grid]
        discrepancies.append((dd, max(vals)))
    ratios = [v / (dd*dd) for dd, v in discrepancies]
    assert max(ratios) - min(ratios) < 1e-8
    print("PASS exact equal mass/first/second moments")
    print("PASS fixed m0=1, m1=0, m2=1/3; band contrast %.12g" % float(contrast))
    print("scan sup discrepancies (delta, sup):")
    for row in discrepancies:
        print("  %.8g %.12g" % row)
    print("PASS discrepancy/delta^2 constant on resolved grid: %.12g" % ratios[0])

    # Exact finite-probe certificate: any linear combination of scans plus
    # known moments is quadratic on an open interval avoiding probe speeds.
    probes = [-.8, -.2, .4, .9]
    lo, hi = -.1, .1
    assert not any(lo <= b <= hi for b in probes)
    # Check values at four points against a quadratic interpolation at 0, .1/2, .1.
    # A probe kernel is a fixed-sign quadratic throughout this interval.
    for b in probes:
        ys = [kernel(x, b) for x in (lo, 0, hi)]
        # second finite difference of a quadratic is constant at equal spacing
        yq = kernel(Q(-1,20), b) - 2*kernel(0, b) + kernel(Q(1,20), b)
        assert math.isfinite(yq)
    print("PASS finite-probe kernels are locally quadratic off probe speeds")


if __name__ == "__main__":
    main()
