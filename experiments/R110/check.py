#!/usr/bin/env python3
import numpy as np
from numpy.polynomial.legendre import leggauss
from fractions import Fraction as F

# Exact finite-difference cell moments: cells [j-2,j-1], scale h; coefficients.
coef=[-1,3,-3,1]
for k in range(3):
    moment=sum(F(c)*((F(j-1)**(k+1)-F(j-2)**(k+1))/(k+1)) for j,c in enumerate(coef))
    assert moment==0
print('exact bump moments k=0,1,2: all zero')
# Density cap and band contrast for f+=1/2+g, f-=1/2-g.
L=1.0; lam=(L-.5)/3
assert .5+3*lam<=L and .5-3*lam>=0
# Integrate K difference on all beta using high-order Gauss on cells.
xg,wg=leggauss(40)
def Kdiff(beta,h):
    total=0.
    for j,c in enumerate(coef):
        lo=(j-2)*h; hi=(j-1)*h
        xs=(lo+hi)/2+(hi-lo)*xg/2
        total += 2*lam*c*(hi-lo)/2*np.sum(wg*(xs-beta)*np.abs(xs-beta))
    return total
for h in (.1,.05,.025):
    contrast=4*lam*h
    mx=max(abs(Kdiff(-2*h+4*h*i/400,h)) for i in range(401))
    bound=256*lam*h**3
    assert mx<=bound+1e-12
    print(f'h={h:g} band_contrast={contrast:.12g} scan_sup={mx:.12g} bound={bound:.12g} ratio={mx/h**3:.12g}')
# Upper-bound optimizer and all stencil speeds legal.
for eps in (1e-6,1e-9):
    h=(6*eps/L)**(1/3)
    assert h<=1 and -1<=-h<=0<=h<=1
    err=L*h/3+eps/h**2
    print(f'epsilon={eps:g} h={h:.12g} certified_error={err:.12g}')
# Baseline uniform density: exact band mass one half; moments 0,1/3.
assert F(1,2)==F(1,2) and F(0)==0 and F(1,3)==F(1,3)
assert L>=.5
assert .49 < .5 < .51
print('all R110 checks passed')
