"""Finite-menu phase discrimination with a common unknown offset."""
from cmath import exp
from fractions import Fraction as F
from itertools import combinations
from math import asin, atan2, cos, isclose, pi, sin, sqrt
from pathlib import Path
import runpy

closure = runpy.run_path(str(Path(__file__).with_name("closure")/"check.py"))
closure["family"]()
trace = closure["trace"]
a, ia = trace(22, (-2, 2, -5))
b, ib = trace(22, (2, -5, -2))
assert a == b == (13, 5, F(1,10)) and ia-ib == F(18,5)
gap = float(ia-ib)


def close(x, y):
    assert isclose(x, y, rel_tol=0, abs_tol=1e-10), (x, y)


def arc(d):
    return abs(atan2(sin(d), cos(d)))


def angle_budget(e, v):
    assert min(e, v) >= 0
    return pi if v == 0 else 2*asin(min(1, e/v))


def threshold(d, v, w):
    if min(v, w) == 0:
        return 0
    return v*w*sin(d/2)/sqrt(v*v+w*w+2*v*w*cos(d/2))


def direct(d, v, w):
    # Minimize half the maximum chord on the shorter arc by bisection.
    lo, hi = 0, d
    for _ in range(80):
        z = (lo+hi)/2
        left = v*abs(exp(1j*z)-1)
        right = w*abs(exp(1j*(z-d))-1)
        if left < right:
            lo = z
        else:
            hi = z
    return max(left, right)/2


for d in (0, 0.1, 1.1, pi/2, pi):
    for v, w in ((1,1), (0.25,1), (0.8,0.3), (0,1), (0,0)):
        e = threshold(d,v,w)
        close(e, direct(d,v,w))
        if min(v,w):
            close(angle_budget(e,v)+angle_budget(e,w), d)
            if d:
                assert angle_budget(0.99*e,v)+angle_budget(0.99*e,w) < d
print("PASS 25 direct chord comparisons and closed threshold checks")
# Asymmetric radius case. Arrange a touching record by choosing the offset.
alpha, beta = 0.6, 0.9
for r, v in ((alpha, 0.5), (beta, 0.75)):
    radius = v*sin(r/2)
    point1, point2 = v, v*exp(1j*r)
    mid = (point1+point2)/2
    close(abs(mid-point1), radius)
    close(abs(mid-point2), radius)
    close(angle_budget(radius,v), r)
print("PASS unequal disk radii: shared midpoint on both boundaries")

gains = (1, 1+5*pi/18, 1+5*pi/9)
limits = [threshold(arc((p-q)*gap), 1, 1) for p,q in combinations(gains,2)]
for value, expected in zip(limits,(1/sqrt(2),0,1/sqrt(2))):
    close(value, expected)
print("PASS menu noise thresholds for pairs 12,13,23", *(round(v,12) for v in limits))
# One channel can always be aligned by a free offset.
for g in gains:
    shift = g*(float(ib)-float(ia))
    close(abs(exp(-1j*g*float(ia))-exp(1j*(shift-g*float(ib)))), 0)
midpoint = (ia+ib)/2
assert max(ia-midpoint, midpoint-ib) == F(9,5)
print("PASS one-gain alias, worst two-candidate radius", ia-midpoint)
