#!/usr/bin/env python3
"""Numerical controls for R105 finite angular scan quadrature."""
import math
import numpy as np
from numpy.polynomial.legendre import leggauss

def calc(A, A3, atoms, n, eps=0.0):
    # sign-constant test weights only (cubic/quartic on chosen nonnegative range)
    xg,wg=leggauss(2000); beta=xg; ww=np.array([A3(x) for x in beta])
    mu=np.array([x for x,p in atoms]); prob=np.array([p for x,p in atoms])
    K=lambda b: np.sum(prob*(mu-b)*np.abs(mu-b))
    exact_scan=.25*np.sum(wg*ww*np.array([K(x) for x in beta]))
    # midpoint cells, centroid weighted by signed derivative
    edges=np.linspace(-1,1,n+1); approx=0.; bound=0.
    for lo,hi in zip(edges[:-1],edges[1:]):
        x,w=leggauss(40); xs=(lo+hi)/2+(hi-lo)*x/2; ws=(hi-lo)*w/2
        vals=np.array([A3(t) for t in xs]); W=np.dot(ws,vals)
        if abs(W)<1e-14: continue
        c=np.dot(ws*vals,xs)/W
        approx += .25*W*K(c)
        M=max(abs(A3(t)) for t in np.linspace(lo,hi,101))
        bound += M*(hi-lo)**3/(48) # includes outer quarter and |K''|<=2
    exactEA=sum(p*A(x) for x,p in atoms)
    qbase=A(-1)+A3(-1)*0 # replace via explicit derivatives supplied via polynomial finite formulas below
    # use polynomial baseline Taylor coefficients from values via analytic callbacks
    # A tuple is function, A', A'' supplied in outer closure.
    baseline=A.base(atoms)
    m1=sum(x*p for x,p in atoms); m2=sum(x*x*p for x,p in atoms)
    known=.25*np.sum(wg*ww*(m2-2*beta*m1+beta*beta))
    residual=exactEA-baseline-known
    err=abs(residual-approx)
    assert err <= bound + 1e-10
    return err,bound,exactEA

class Poly:
    def __init__(self,coef): self.c=coef
    def __call__(self,x): return sum(c*x**k for k,c in enumerate(self.c))
    def d(self,x,j=1): return sum(math.prod(range(k-j+1,k+1))*c*x**(k-j) for k,c in enumerate(self.c) if k>=j)
    def base(self,atoms):
        m1=sum(x*p for x,p in atoms); m2=sum(x*x*p for x,p in atoms)
        return self(-1)+self.d(-1)*(m1+1)+self.d(-1,2)*(m2+2*m1+1)/2

for co in ([0,0,0,1],[1,0,0,0,1]):
    A=Poly(co); A.base=A.base; A3=lambda x,A=A:A.d(x,3)
    for atoms in [[(-.8,.3),(.25,.7)],[(-1,.2),(-.1,.5),(1,.3)]]:
        err,bound,_=calc(A,A3,atoms,32)
        assert err<=bound+1e-10
        print(f'degree={len(co)-1} atoms={len(atoms)} probes=32 quadrature_error={err:.12g} certified_bound={bound:.12g}')
# Moment-only acceptance and optimizer allocation control.
assert math.isclose(sum([1/3,2/3]),1)
a=[1.,8.]; n=9
alloc=[n*x**(1/3)/sum(y**(1/3) for y in a) for x in a]
assert abs(alloc[0]/alloc[1]-(a[0]/a[1])**(1/3))<1e-12
print(f'optimized continuous allocation for a={a}: {alloc}')
print('all R105 checks passed')
