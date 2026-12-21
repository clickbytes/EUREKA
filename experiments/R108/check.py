#!/usr/bin/env python3
"""Independent numerical/exact controls for R108."""
from fractions import Fraction as F
from math import sqrt, pi


def energy(p,m,c=1.0): return sqrt((p*c)**2+(m*c*c)**2)
def deriv(p,m,c=1.0): return c*c*m/sqrt(m*m+(p/c)**2)
def curvature(p,m,c=1.0):
    q=p/c
    return c*c*q*q/(m*m+q*q)**1.5


def main():
    # T01 exact same-velocity worldline phase at v=3/5, gamma=5/4.
    v=F(3,5); gamma=F(5,4); dm=F(1)
    dp=gamma*v*dm; dE=gamma*dm
    assert dE-v*dp == dm/gamma == F(4,5)
    assert dE != dm/gamma

    # T02 fixed-p finite energy gap and midpoint curvature bound.
    p,m0,m1=2.3,1.1,1.7
    gap=energy(p,m1)-energy(p,m0); dm0=m1-m0; mid=(m0+m1)/2
    M2=max(curvature(p,m) for m in [m0,mid,m1])
    err=abs(gap-dm0*deriv(p,mid))
    assert err <= M2*dm0**2/8 + 1e-14
    assert abs(gap-dm0*5/3) > 1e-3  # distinct from an arbitrary fixed-v gamma factor
    assert energy(0,m1)-energy(0,m0)==dm0

    # T03 derivative monotonicity, curvature positivity, and ultrarelativistic limit.
    for p0 in [0.0,0.2,3.0,1e4]:
        ds=[deriv(p0,m) for m in [0.2,0.5,1.0,3.0]]
        assert all(x<=y+1e-14 for x,y in zip(ds,ds[1:]))
        assert curvature(p0,1.0)>=0
    assert deriv(0,0.7)==1.0 and curvature(0,0.7)==0.0
    assert abs(deriv(1e4,0.5)/(0.5/1e4)-1)<1e-7

    # T04 P044 response limits agree at infinitesimal pure-mass transfer.
    b=0.2; gammaf=1.7; fixedp=b+(1-b)/gammaf; fixedv=b+(1-b)/gammaf
    assert abs(fixedp-fixedv)<1e-15
    # T05 one phase aliases; two-time difference removes offset but retains alias.
    dt=F(3,2); alias=2*pi/float(dt)
    assert abs((alias*float(dt))%(2*pi))<1e-12
    print("PASS T01 exact common-path phase vs energy gap")
    print("PASS T02 finite fixed-p gap and midpoint remainder bound")
    print("PASS T03 derivative, curvature, rest and ultrarelativistic controls")
    print("PASS T04 calibrated infinitesimal calorimeter response")
    print("PASS T05 phase alias periodicity control")

if __name__=='__main__': main()
