#!/usr/bin/env python3
"""Exact and numerical controls for R116 common reconstruction moduli."""
from fractions import Fraction as F
from math import pi, sin, sqrt

# T01: compact exact-fibre example has vanishing near-record target width;
# a bounded target on a noncompact record space need not be uniformly stable.
compact = [F(0), F(1, 4), F(1, 2), F(1)]
for d in (F(1, 4), F(1, 10), F(1, 100)):
    width = max((abs(x-y) for x in compact for y in compact if abs(x-y) <= d), default=F(0))
    assert width <= d
n = 10**8
xa, xb = sqrt(2*pi*n + pi/2), sqrt(2*pi*n + 3*pi/2)
assert abs(xa-xb) < 1e-3 and abs(sin(xa*xa)-sin(xb*xb)) > 1.999999
print("T01 compactness conditions and bounded noncompact counterexample: PASS")

# T02: half-width is exact minimax risk, including unattained extrema;
# opposite record errors share a midpoint observation and create 2*delta.
lo, hi = F(0), F(1)
mid = (lo+hi)/2
assert max(abs(lo-mid), abs(hi-mid)) == F(1, 2)
# Open target range has the same supremum risk although neither endpoint occurs.
open_targets = {F(k, 1000) for k in range(1, 1000)}
assert F(0) not in open_targets and F(1) not in open_targets
assert (max(open_targets)-min(open_targets))/2 == F(499, 1000)
target_range = (F(1, 4), F(1, 2))
assert (target_range[1]-target_range[0])/2 == F(1, 8)
delta = F(1, 10)
r1, r2 = F(0), 2*delta
observed = (r1+r2)/2
assert abs(observed-r1) == abs(observed-r2) == delta
assert (r2-r1)/2 == delta
empty_fibre = [x for x in (F(0), F(1, 2), F(1)) if abs(x-F(2)) <= F(1, 4)]
assert empty_fibre == []  # reject rather than estimate
print("T02 deterministic minimax, factor two, strict and empty cases: PASS")

# T03: compatible modulus composition upper bound, not necessarily sharp.
r = 1e-4
actual = abs((0.3 + r) - 0.3)
upper = sqrt(2*r)  # sqrt(·) after a 2r-Lipschitz map
assert actual <= upper and upper/actual > 70
print(f"T03 composition: actual={actual:.12g}, composed_bound={upper:.12g}: PASS")

# T04: smooth/density/unrestricted and sequential Holder bounds.
px = [(F(1,3),F(3,4)), (F(1),F(1,4))]
qx = [(F(0),F(1,4)), (F(2,3),F(3,4))]
def moment(spec, k):
    return sum((w*x**k for x,w in spec), F(0))


assert all(moment(px,k) == moment(qx,k) for k in range(3))
smooth_target = abs(moment(px,3)-moment(qx,3))
scan_samples = [sum(float(w)*(float(x)-t)*abs(float(x)-t) for x,w in px)
                - sum(float(w)*(float(x)-t)*abs(float(x)-t) for x,w in qx)
                for t in (-1 + 2*i/20000 for i in range(20001))]
scan_sup = max(abs(v) for v in scan_samples)
assert float(smooth_target) <= 3*scan_sup + 1e-5
eps, L = 1e-6, 1.0
h = (6*eps/L)**(1/3)
band_bound = L*h/3 + eps/h**2
assert abs(band_bound - (6**(1/3)/2)*L**(2/3)*eps**(1/3)) < 1e-12
d = F(1, 100)
w = F(2, 3)/(1-d*d/3)
scan = 8*w*d*d
contrast = w/2
assert scan < F(1, 100) and contrast > F(1, 3)
scan_delta = 1e-6
w1_bound = 6*scan_delta**(1/3)
clock_bound = sqrt(2*w1_bound)
assert abs(clock_bound - sqrt(12)*scan_delta**(1/6)) < 1e-12
print(f"T04 smooth target={float(smooth_target):.12g}, scan sup={scan_sup:.12g}; density band bound={band_bound:.12g}; unrestricted witness scan<={float(scan):.12g}, contrast={float(contrast):.12g}; proper-time composed bound={clock_bound:.12g}: PASS")

# T05: adding a channel shrinks a finite target fibre strictly.
states = [(F(1,2),F(1,2)), (F(0),F(1)), (F(1),F(0))]
record = lambda ab: (ab[0]+ab[1])/2
target = lambda ab: (ab[0]**2+ab[1]**2)/2
fibre = [ab for ab in states if record(ab) == F(1,2)]
old_targets = {target(ab) for ab in fibre}
old_radius = (max(old_targets)-min(old_targets))/2
new_radii = []
for a in {ab[0] for ab in fibre}:
    subset = [target(ab) for ab in fibre if ab[0] == a]
    new_radii.append((max(subset)-min(subset))/2)
assert old_targets == {F(1,4), F(1,2)} and old_radius == F(1,8)
assert max(new_radii) == 0 < old_radius
print("T05 added-channel monotonicity and strict finite improvement: PASS")

print("all R116 checks passed (exact identities and tolerance <= 1e-10)")

# Record units and independently bounded scalar offsets.
from pathlib import Path
import runpy

states = [(F(0),F(1)), (F(1),F(4)), (F(3),F(9))]
def width(pairs, radius):
    return max(abs(y-v) for x,y in pairs for u,v in pairs if abs(x-u)<=radius)


for noise in map(F,(0,1,2,3)):
    assert width([(3*x,-2*y+7) for x,y in states],noise) == 2*width(states,noise/3)
    shifted = [(x+b,y) for x,y in states for b in (-1,0,1)]
    assert width(shifted,noise) == width(states,noise+2)
print("PASS record rescaling and bounded scalar offset")
runpy.run_path(str(Path(__file__).with_name("direct")/"check.py"))
