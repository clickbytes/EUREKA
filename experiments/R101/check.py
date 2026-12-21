#!/usr/bin/env python3
"""Independent exact and high precision controls for R101 targets."""
from fractions import Fraction as F
from itertools import permutations
from math import sqrt


def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def norm2(a): return a[0]*a[0]-a[1]*a[1]
def future_timelike(a): return a[0]>0 and norm2(a)>0


def main():
    # T01: final strict timelike plus future-null remaining increments implies
    # each earlier prefix is future timelike. Exact rational arithmetic.
    p0=(F(20),F(0)); qs=[(F(1),F(1)),(F(2),F(-2)),(F(3),F(3))]
    pf=p0
    for q in qs: pf=sub(pf,q)
    assert pf==(F(14),F(-2)) and norm2(pf)==192 and future_timelike(pf)
    for order in permutations(qs):
        p=p0
        for q in order:
            assert future_timelike(p)
            p=sub(p,q)
            assert future_timelike(p)
        assert p==pf
    null=(F(1),F(1)); assert norm2(null)==0
    assert norm2(add(null,(F(2),F(-2))))>0

    # T02: enumerate all six orders with exact rational mass-phase action
    # sum M^2/E. Values are exact fractions; endpoints are equal.
    actions={}
    tau_sums={}
    for order in permutations(qs):
        p=p0; action=F(0); tau=0.0
        for q in order:
            m2=norm2(p)
            action += m2/p[0]
            tau += sqrt(float(m2))/float(p[0])
            p=sub(p,q)
        actions[order]=action; tau_sums[order]=tau
        assert p==pf
    assert min(actions.values())==F(13108,255)
    assert max(actions.values())==F(18052,323)
    assert len(set(actions.values()))==6 and max(tau_sums.values())>min(tau_sums.values())
    # Two-photon control retained from P053.
    p2=(F(10),F(0)); qa=(F(1),F(1)); qb=(F(2),F(-2))
    xa=sub(p2,qa); xb=sub(p2,qb)
    assert norm2(xa)==80 and norm2(xb)==60

    # T03: phi monotonic in E, decreasing in |p| and null/rest limits.
    c=F(1); phi=lambda E,p:E-c*c*p*p/E
    assert phi(F(5),F(2))>phi(F(4),F(2))
    assert phi(F(5),F(1))>phi(F(5),F(2))
    assert phi(F(3),F(3))==0 and phi(F(3),F(0))==3

    # T04 exact rational equal-velocity relation: v=3/5, gamma=5/4,
    # delta m=1, delta p=gamma*v*delta m=3/4, delta E=gamma*delta m=5/4.
    v=F(3,5); gamma=F(5,4); dm=F(1)
    dp=gamma*v*dm; dE=gamma*dm
    assert dE-v*dp==dm/gamma==F(4,5)
    # Fixed-p derivative dE/dm=m/E=1/gamma.
    m=F(4,5); momentum=F(3,5); energy=(m*m+momentum*momentum)**0.5
    assert abs(float(m/energy)-float(1/gamma))<1e-15

    # T05 total conservation is exact; it alone does not determine ordering.
    assert sub(p0, (sum(q[0] for q in qs),sum(q[1] for q in qs)))==pf
    print("PASS T01 exact future-cone prefix and null controls")
    print("PASS T02 all six exact phase-action sums and proper-time order spread")
    print("PASS T03 monotone integrand and null/rest limits")
    print("PASS T04 exact equal-velocity phase and fixed-p derivative")
    print("PASS T05 four-momentum conservation control")

if __name__=='__main__': main()
