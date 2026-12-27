"""Registered four-gate identities, finite transfers and adverse detector inputs."""
import sympy as sp
from decimal import Decimal as D, localcontext

a,b,c,d,L,x,t=sp.symbols('a b c d L x t',positive=True)
def ground(z):
    return z-L+L/z


def cross(row):
    i,j,k,m=row
    return (i-k)*(j-m)/((i-m)*(j-k))


roots=[a,b,c,d]
delta=L*(b-a)*(d-c)/((a*d-L)*(b*c-L))
assert sp.cancel(1-cross(list(map(ground,roots)))/cross(roots)-delta)==0
curve=(t-a)*(d-t)/(t*t-L)
assert sp.cancel(curve.diff(t)*(t*t-L)**2+(a+d)*t*t-2*(a*d+L)*t+L*(a+d))==0
print("PASS P188 ordered projective determinant and maximizing polynomial")
assert sp.cancel(ground(1+x+t)-ground(1+x)-ground(1+x).diff(x)*t-L*t*t/((1+x)**2*(1+x+t)))==0
motion=L*t*t/((1+x)**2*(1+x+t))
alias=L*(1+t*t/((x+t)*(1+x)**2))
assert sp.cancel((alias-L)*(x+t)/(1+x+t)-motion)==0
print("PASS D5-03 electromagnetic tangent escape")
free=1+x
rest=ground(free)
incoming=(free**2-rest**2)/(2*rest)
outgoing=(free**2-rest**2)/(2*free)
assert sp.cancel(incoming/outgoing-free/rest)==0
assert sp.cancel(incoming+rest/2-free**2/(2*rest))==0
print("PASS D5-01 reciprocal recoil orientations")
def neutral(m):
    return m+x-L*m*x/(m+x)


nuclear=neutral(d)
assert sp.cancel(nuclear.diff(x,2)-2*L*d*d/(d+x)**3)==0
assert sp.cancel(nuclear.diff(d,2)+2*L*x*(-x)/(d+x)**3)==0
assert sp.cancel(nuclear.diff(x,2)*nuclear.diff(d,2)-nuclear.diff(x,d)**2)==0
print("PASS D6-01 reduced-mass Hessian")
chord=(ground(b)-ground(a))/(b-a)
assert sp.cancel(chord-1+L/(a*b))==0
assert sp.cancel((ground(c)-ground(b))/(c-b)-chord-L*(c-a)/(a*b*c))==0
print("PASS D2-02 oriented path support")
with localcontext() as ctx:
    ctx.prec=125
    pivot=D(1)/1836
    law=D(1)/(2*137**2)
    for w in [D('.02'),1-(-D('1.72e-21')).exp()]:
        h=2*pivot*w/3
        u1,u2,u3,u4=[1+pivot*(1-w)+index*h for index in range(4)]
        defect=law*h*h/((u1*u4-law)*(u2*u3-law))
        width=(1-(1-defect)**(D(1)/16))/2
        alpha=-((1-pivot*w*w/((1+pivot)**2-pivot**2*w**2)).ln())/2
        print("P188 equal spacing, discrepancy, prospective fraction, D5-03 center-held alias",
              format(w,'.7E'), format(defect,'.9E'),format(width,'.9E'),format(alpha,'.9E'))
    assert D('1e-53')<defect<D('1.1e-53')
