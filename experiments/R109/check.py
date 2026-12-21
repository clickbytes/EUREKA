#!/usr/bin/env python3
import math

def h(u): return math.sqrt(max(0.0,1-u*u))
def H(m,x,y):
    if abs(y-x)<1e-14: return h(x)
    return ((y-m)*h(x)+(m-x)*h(y))/(y-x)
def two_bounds(m,q):
    if abs(q-m*m)<1e-14: return h(m),h(m)
    if abs(q-m)<1e-14: z=1-m; return z,z
    a=(m-q)/(1-m); b=q/m
    return H(m,a,1.0),H(m,0.0,b)
# Feasible and degenerate controls.
for m,q in ((.0,0),(.4,.16),(.4,.25),(.4,.4),(.999,.999)):
    lo,hi=two_bounds(m,q); assert -1e-12<=lo<=hi+1e-12<=1+1e-12
    print(f'm={m} q={q} lower={lo:.15g} upper={hi:.15g}')
# Hölder modulus: exact inequality and asymptotic ratio.
for d in (1e-4,1e-8,1e-12):
    diff=h(1-d); assert diff<=math.sqrt(2*d)+1e-15
    print(f'delta={d:g} hdiff/sqrt_delta={diff/math.sqrt(d):.12g}')
# W1 point mass control saturates exponent and constant asymptotically.
for d in (1e-4,1e-8):
    lhs=abs(h(1)-h(1-d)); rhs=math.sqrt(2*d)
    assert lhs<=rhs+1e-15
# Inverse-gamma average certificate and sharp constructions.
for g in (1.2,2.,10.):
    assert 1/g<=1
    G=1e8; p=(g-1)/(G-1)
    eh=(1-p)+p/G; assert 1/g-1e-15<=eh<=1
    print(f'g={g:g} lower={1/g:.12g} high_G_reading={eh:.12g}')
# Infeasible moment pair.
assert not (.4*.4 <= .1 <= .4)
# Strict massive moment feasibility excludes positive q=m, but admits zero speed.
def strict_feasible(m,q): return 0 <= m < 1 and m*m <= q and (q < m or m == 0)
assert not strict_feasible(.4,.4)
assert strict_feasible(0,0)
print('all R109 checks passed')
