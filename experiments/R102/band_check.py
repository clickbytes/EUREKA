#!/usr/bin/env python3
"""Independent exact and numeric controls for R102 T01/T05 band pair."""
from fractions import Fraction as Q

# Local signed difference nu+ - nu- on scaled nodes (-1,-1/3,1/3,1).
weights = (Q(-1,4), Q(3,4), Q(-3,4), Q(1,4))
nodes = (-1, Q(-1,3), Q(1,3), 1)
for k in range(3):
    assert sum(w*x**k for w,x in zip(weights,nodes)) == 0
assert Q(1,4) - Q(3,4) == Q(-1,2)  # local band mass difference
s = Q(1,3)
for d in (Q(1,10), Q(1,100), Q(1,1000)):
    w = (1-s)/(1-d*d/3)
    assert 0 < w < 1
    second = w*d*d/3 + (1-w)
    assert second == s
    contrast = w/2
    assert contrast > Q(1,3)
    print(f'd={float(d):g} w={float(w):.12g} contrast={float(contrast):.12g} scan_bound={float(8*w*d*d):.12g}')

# Dense independent scan check of actual full measures.
def K(sign, beta, d, w):
    local = ((-d/3, .75), (d, .25)) if sign == '+' else ((-d, .25), (d/3, .75))
    common = ((-1., .5), (1., .5))
    return w*sum(a*(x-beta)*abs(x-beta) for x,a in local) + (1-w)*sum(a*(x-beta)*abs(x-beta) for x,a in common)
for d in (0.1, 0.01, 0.001):
    w = (2/3)/(1-d*d/3)
    mx = max(abs(K('+', -1+2*i/20000, d, w)-K('-', -1+2*i/20000, d, w)) for i in range(20001))
    assert mx <= 8*w*d*d + 1e-12
    print(f'numeric d={d:g} max_scan_difference={mx:.12g}')
print('exact controls passed: normalization, m1=0, m2=1/3, band contrast=w/2')
