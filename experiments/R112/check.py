#!/usr/bin/env python3
"""Exact and numerical controls for R112's two-channel spectral inverse."""
from fractions import Fraction as F
from math import exp, log


def tail(lines, q):
    """Inclusive tail measure on [q, infinity)."""
    return sum((w for x, w in lines if x >= q), F(0))


# T01: independent channels invert to direction-resolved contributions.
ap, am = F(3, 5), F(1, 4)
pressure, flux_over_c = ap - am, ap + am
assert (flux_over_c + pressure) / 2 == ap
assert (flux_over_c - pressure) / 2 == am
q = F(3, 2)
assert q**2 * (q**-2 * F(7, 9)) == F(7, 9)
def separate(force, flux):
    if flux < abs(force):
        raise ValueError("negative directional contribution")
    return (flux+force)/2, (flux-force)/2


assert separate(pressure, flux_over_c) == (ap, am)
for force in (F(-2), F(2)):
    try:
        separate(force, F(1))
        raise AssertionError("inconsistent channels accepted")
    except ValueError:
        pass
for weight in (F(2), F(3)):
    assert tail([(F(1), weight)], F(1)) == weight
    assert tail([(F(1), weight)], F(101,100)) == 0
print("T01 exact channel sum/difference and Doppler inversion: PASS")

# T02: line threshold is inclusive; mixed lines superpose; domain endpoints.
lines = [(F(1, 2), F(1, 3)), (F(1), F(1, 2)), (F(2), F(1, 6))]
assert tail(lines, F(1)) == F(2, 3)
assert tail(lines, F(100, 101)) == F(2, 3)
assert tail(lines, F(100, 99)) == F(1, 6)
a = log(2)
qlo, qhi = exp(-a), exp(a)
assert abs(qlo - 0.5) < 1e-14 and abs(qhi - 2.0) < 1e-14
print("T02 threshold atom, mixed lines, and finite endpoints: PASS")

# T03: error propagation and worst endpoint amplification.
eps_p, eps_q = 2e-8, 4e-8
eps_a = (eps_p + eps_q) / 2
for qv in (qlo, 1.0, qhi):
    assert qv*qv*eps_a <= exp(2*a)*eps_a + 1e-20
assert abs(exp(2*a) - 4.0) < 1e-12
assert abs((eps_p + eps_q)/2 - 3e-8) < 1e-20
def monotone_intervals_feasible(intervals):
    return all(lo <= hi for lo, hi in intervals) and all(
        intervals[i][1] >= intervals[j][0]
        for i in range(len(intervals)) for j in range(i + 1, len(intervals))
    )


assert not monotone_intervals_feasible([(0, 1), (0, 10), (5, 6)])
assert monotone_intervals_feasible([(0, 4), (1, 3), (2, 2.5)])
print("T03 noise bound and rapidity condition factor: PASS")

# T04: two positive, distinct spectra with equal total and photon count.
xs = [F(1, 10), F(1, 5), F(2, 5)]
ma = [F(5, 12), F(1, 12), F(1, 2)]
mb = [F(1, 4), F(7, 12), F(1, 6)]
spec_a, spec_b = list(zip(xs, ma)), list(zip(xs, mb))
assert all(w > 0 for w in ma + mb)
assert sum(ma) == sum(mb) == 1
assert sum((w/x for x, w in spec_a), F(0)) == sum((w/x for x, w in spec_b), F(0)) == F(35, 6)
for qv in (F(1, 2), F(1), F(2)):
    assert tail(spec_a, qv) == tail(spec_b, qv) == 0
assert tail(spec_a, F(2, 5)) == F(1, 2)
assert tail(spec_b, F(2, 5)) == F(1, 6)
# Any finite grid has an open gap. A three-line null vector preserves both
# total energy and inverse-frequency moment while changing interior tails.
grid_xs = [F(11, 10), F(6, 5), F(7, 5)]
v = [1/grid_xs[1] - 1/grid_xs[2],
     1/grid_xs[2] - 1/grid_xs[0],
     1/grid_xs[0] - 1/grid_xs[1]]
assert sum(v, F(0)) == 0
assert sum((vi/xi for vi, xi in zip(v, grid_xs)), F(0)) == 0
baseline, lam = [F(1), F(1), F(1)], F(1, 10)
grid_a = [(x, b + lam*vi) for x, b, vi in zip(grid_xs, baseline, v)]
grid_b = [(x, b - lam*vi) for x, b, vi in zip(grid_xs, baseline, v)]
assert all(w > 0 for x, w in grid_a + grid_b)
for qv in (F(1, 2), F(1), F(3, 2), F(2)):
    assert tail(grid_a, qv) == tail(grid_b, qv)
assert tail(grid_a, F(6, 5)) != tail(grid_b, F(6, 5))
print("T04 finite-window null witness, equal total/count, separation: PASS")

# T05: exact band identity and smooth-target deterministic error envelope.
measure = [(F(1, 2), F(1, 5)), (F(1), F(1, 2)), (F(2), F(3, 10))]
band_a, band_b = F(1, 2), F(3, 2)
band = sum((w for x, w in measure if band_a <= x < band_b), F(0))
assert tail(measure, band_a) - tail(measure, band_b) == band == F(7, 10)
L, h, qhi, eps, variation = 2.0, 0.01, 1.5, 1e-6, 1.0
smooth_bound = (qhi*qhi*eps + L*h/2)*variation
assert smooth_bound >= 0 and abs(smooth_bound - 0.01000225) < 1e-12
band_bound = 2*qhi*qhi*eps + L*h
assert abs(band_bound - 0.0200045) < 1e-12
print("T05 exact band and smooth/grid bounds: PASS")

print("all R112 checks passed (exact identities and tolerance <= 1e-10)")
