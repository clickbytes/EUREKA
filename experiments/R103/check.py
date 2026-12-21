#!/usr/bin/env python3
import math
from fractions import Fraction as F

def h(x): return math.sqrt(max(0.0,1-x*x))
def H(m,x,y):
    if abs(y-x)<1e-14: return h(x)
    return ((y-m)*h(x)+(m-x)*h(y))/(y-x)
def bounds(B,m,q):
    if abs(q-m*m)<1e-14: return h(m),h(m)
    if abs(B*m-q)<1e-14: z=(1-m/B)+m/B*h(B); return z,z
    a=(B*m-q)/(B-m); b=q/m
    return H(m,a,B),H(m,0,b)
# Exact rational feasibility and unique boundary laws.
assert F(1,4)**2 <= F(1,10) <= F(4,5)*F(1,4)
assert F(1,4)**2 == F(1,16)
assert F(1,5) == F(4,5)*F(1,4)
# Degenerate moment controls and feasible interior ordering.
for B,m,q in ((.8,.4,.16),(.8,.4,.2),(.8,.4,.32),(.99,.4,.25),(.8,.001,.0005)):
    lo,hi=bounds(B,m,q)
    assert lo <= hi + 1e-12
    if abs(q-m*m)<1e-14 or abs(B*m-q)<1e-14: assert abs(hi-lo)<1e-11
    print(f'B={B} m={m} q={q} L={lo:.15g} U={hi:.15g} width={hi-lo:.6g}')
# Width / variance asymptotic coefficient independent numerical check.
B,m=.8,.4
hp=-m/math.sqrt(1-m*m)
coef=(1-math.sqrt(1-m*m)+m*hp)/m**2 - (math.sqrt(1-B*B)-math.sqrt(1-m*m)-hp*(B-m))/(B-m)**2
for v in (1e-4,5e-5,2.5e-5):
    lo,hi=bounds(B,m,m*m+v)
    ratio=(hi-lo)/v
    assert abs(ratio-coef)<0.02
    print(f'v={v:g} width_over_v={ratio:.12g} asymptotic={coef:.12g}')
# Maximum-variance one-sided width derivative and finite noisy certificate.
B,m=.8,.4
def width_delta(delta): return bounds(B,m,B*m-delta)[1]-bounds(B,m,B*m-delta)[0]
eps=1e-7
cmax=width_delta(eps)/eps
assert cmax >= -1e-8
print(f'max-variance width/delta={cmax:.12g} (nonnegative)')
# A bounded noisy-moment rectangle has a finite robust range for fixed B<1.
vals=[]
for i in range(101):
    mm=.39+.02*i/100
    for j in range(101):
        qq=.19+.02*j/100
        if mm*mm <= qq <= B*mm:
            vals.extend(bounds(B,mm,qq))
assert vals and min(vals)>=0 and max(vals)<=1
print(f'finite noisy-record envelope=[{min(vals):.12g},{max(vals):.12g}]')
# Third-moment Taylor remainder bound tested with a finite probability law.
B=.8; xs=[0,.2,.6,.8]; ws=[.1,.2,.3,.4]
mu=sum(w*x for w,x in zip(ws,xs)); q=sum(w*x*x for w,x in zip(ws,xs)); r=sum(w*x**3 for w,x in zip(ws,xs))
v=q-mu*mu
h4max=3*(1+4*B*B)/(1-B*B)**(7/2) # conservative bound on |h''''|
central3=r-3*mu*q+2*mu**3
approx=h(mu)-central3*0 # computed exact coefficients below
h2=-(1-mu*mu)**(-1.5); h3=-3*mu*(1-mu*mu)**(-2.5)
approx=h(mu)+h2*v/2+h3*central3/6
actual=sum(w*h(x) for w,x in zip(ws,xs))
assert abs(actual-approx)<=h4max*B*B*v/24+1e-12
print(f'third-moment Taylor residual={actual-approx:.12g}; bound={h4max*B*B*v/24:.12g}')
print('all R103 checks passed')
