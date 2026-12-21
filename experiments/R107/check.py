#!/usr/bin/env python3
"""Exact endpoint and moment-mismatch controls for R107/P060."""
from fractions import Fraction as F
import math

def moment(atoms,k):
    return sum((w*x**k for x,w in atoms), F(0))

def scan(atoms,t):
    return sum((w*(x-t)*abs(x-t) for x,w in atoms), F(0))

def main():
    p=[(-F(1),F(1,4)),(F(1,2),F(3,4))]
    q=[(-F(1,2),F(3,4)),(F(1),F(1,4))]
    a=moment(p,1)-moment(q,1)
    b=moment(p,2)-moment(q,2)
    assert moment(p,0)==moment(q,0)==1
    assert scan(p,1)-scan(q,1)==-b+2*a
    assert scan(p,-1)-scan(q,-1)==b+2*a
    for t in (F(3,2),F(2),-F(3,2),-F(2)):
        pred=(-b+2*t*a) if t>=1 else (b-2*t*a)
        assert scan(p,t)-scan(q,t)==pred
    print(f"PASS exact endpoint identities a={a} b={b}")
    kplus=scan(p,1)-scan(q,1); kminus=scan(p,-1)-scan(q,-1)
    assert (kplus+kminus)/4==a
    assert (kminus-kplus)/2==b
    print("PASS endpoint moment inversion and polynomial extensions")
    assert abs(a)<=2 and 0<=moment(p,2)<=1 and 0<=moment(q,2)<=1
    for D in (F(1,8),F(1,64),F(1,512)):
        h=D**(F(1,3))
        assert math.isclose(4*D/h**2+2*h,6*D**(F(1,3)),rel_tol=1e-12)
    for eta1,eta2 in ((F(1,10),F(1,20)),(F(0),F(1,8))):
        for h in (F(0),F(1,2),F(1)):
            assert eta2+2*eta1*(1+h)<=eta2+4*eta1
    print("PASS moment ranges, h-independent extension cap and smoothing constant")

if __name__=="__main__": main()
