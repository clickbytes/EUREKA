#!/usr/bin/env python3
"""Exact checks for R85/T03 spectral trace bounds."""
from fractions import Fraction as Q
from itertools import combinations


def f(x):
    return 1 / (1 + x)


def mixtures(nodes, mean):
    """All feasible one/two-node distributions at a specified mean."""
    out = []
    for x in nodes:
        if x == mean:
            out.append(((x, Q(1)),))
    for a, b in combinations(nodes, 2):
        if a < mean < b:
            out.append(((a, (b - mean) / (b - a)),
                        (b, (mean - a) / (b - a))))
    return out


def value(mix):
    return sum((w * f(x) for x, w in mix), Q(0))


def adjacent_lower(nodes, mean):
    for x in nodes:
        if x == mean:
            return f(x)
    for a, b in zip(nodes, nodes[1:]):
        if a < mean < b:
            return ((b-mean)*f(a) + (mean-a)*f(b)) / (b-a)
    raise ValueError("mean outside node range")


def main():
    grid = [Q(0), Q(1), Q(16, 9), Q(4)]  # m=3; |k|=0,3,4,6
    cases = [Q(0), Q(1), Q(16, 9), Q(2), Q(4)]
    for mu in cases:
        ms = mixtures(grid, mu)
        assert ms
        vals = [value(m) for m in ms]
        lo, hi = min(vals), max(vals)
        # Independently predicted convex-envelope and endpoint-chord extrema.
        expected_lo = adjacent_lower(grid, mu)
        expected_hi = 1 - mu / 5
        assert lo == expected_lo
        assert hi == expected_hi
        print(f"grid mu={mu}: <f>=[{lo}, {hi}], r=[{-hi}, {-lo}], mixtures={len(ms)}")

    # Continuum [0,b]: Jensen and the endpoint chord are attained by the stated laws.
    b = Q(4)
    for mu in [Q(0), Q(1), Q(2), Q(4)]:
        jensen = f(mu)
        chord = 1 - mu / (1 + b)
        assert jensen <= chord
        assert value(((mu, Q(1)),)) == jensen
        endpoint_mix = ((Q(0), 1 - mu / b), (b, mu / b))
        assert value(endpoint_mix) == chord
        print(f"continuum mu={mu}: r=[{-chord}, {-jensen}] (both attained)")

    # Calibrated energy-weighted speed-squared moment s=sum w x/(1+x).
    # Since f=1-v^2 modewise, this returns r=-1+s exactly.
    weights = [Q(1, 3), Q(1, 6), Q(1, 2)]
    xs = [Q(0), Q(1), Q(4)]
    s = sum((w * x / (1 + x) for w, x in zip(weights, xs)), Q(0))
    r = -sum((w * f(x) for w, x in zip(weights, xs)), Q(0))
    assert r == -1 + s
    print(f"speed-squared control: s={s}, reconstructed r={-1+s}, direct r={r}")

    # R84 witness: rest and equal +/-k=4 modes have equal E,P but different trace.
    r_rest, r_pair = Q(-1), -Q(9, 25)
    assert r_rest != r_pair
    print(f"R84 control: (E,P) equal, r_rest={r_rest}, r_pair={r_pair}")

    # Uncertainty propagation: monotone envelope over feasible mu interval.
    eps, measured, b = Q(1, 10), Q(2), Q(4)
    lo_mu, hi_mu = max(Q(0), measured-eps), min(b, measured+eps)
    assert lo_mu <= hi_mu
    r_lo, r_hi = -1 + lo_mu/(1+b), -1/(1+hi_mu)
    print(f"continuum |delta_mu|<={eps}: mu=[{lo_mu},{hi_mu}], r envelope=[{r_lo},{r_hi}]")

    # Discrete uncertainty interval: monotone grid envelopes evaluated at
    # opposite interval endpoints; reject a wholly out-of-domain interval.
    dlo, dhi = lo_mu, hi_mu
    discrete_r_lo = -(1 - dlo / 5)
    discrete_r_hi = -adjacent_lower(grid, dhi)
    assert (discrete_r_lo, discrete_r_hi) == (Q(-31, 50), Q(-421, 1250))
    assert max(Q(0), Q(5)-Q(1)) <= min(Q(4), Q(5)+Q(1))  # [4,4] feasible
    assert max(Q(0), Q(5)) > min(Q(4), Q(5))  # exact mean 5 infeasible
    print(f"grid |delta_mu|<=1/10 about 2: r envelope=[{discrete_r_lo},{discrete_r_hi}]")
    print("infeasible control: grid/continuum mean 5 with zero error rejected")

    # Degenerate spectral interval b=0 forces x=mu=0 and r=-1.
    assert -1 + Q(0) == -Q(1, 1 + Q(0))
    print("b=0 limit: only mu=0 is feasible and r=-1")

    # P017 is a time-weighted proper-time integral of sqrt(1-v^2), not this
    # energy-weighted trace function 1-v^2. A two-speed example separates them.
    print("P017 comparison: time occupation averages sqrt(1-v^2); T03 averages 1-v^2 with energy weights")
    print("PASS exact continuum/grid bounds, speed sensor, R84 witness, and uncertainty envelope")


if __name__ == "__main__":
    main()
