"""Finite charge transport. Deterministic analytical and level checks only."""
from decimal import Decimal as D, localcontext
from fractions import Fraction
from itertools import product
import sympy as sy

x, z, k, ell, s = sy.symbols('x z k ell s',real=True)
a, b, d, f, g, j = sy.symbols('a b d f g j',positive=True)
A,B,C = a+b*x,d+f*x,g+j*x
P,Q = B/C,A/C
u,v = sy.diff(A/B,x)/(A/B), sy.diff(Q,x)/Q
assert sy.cancel(P*u*(b*g-a*j)-v*(b*d-a*f)) == 0
assert sy.cancel(P-(b*d-a*f)/(b*g-a*j)-Q*(f*g-d*j)/(b*g-a*j)) == 0
assert sy.cancel(P*u-k*v+Q*sy.diff((P-k)/Q,x)) == 0
assert sy.cancel((k+ell*x)*(1/x-ell/(k+ell*x))-k/x) == 0
print("PASS D2-05 simultaneous transport and converse")
def accepts(box, direction):
    vals=[p*(a-b)-direction*(a-c) for a,b,c,p in product(*box)]
    return min(vals)<=0<=max(vals)


first = [(3,4),(2,),(1,),(1,)]
pole = [(2,),(1,),(1,3),(1,)]
assert not accepts(first,Fraction(3,4))
assert not accepts(first,Fraction(33,40))
assert accepts(first,Fraction(2,3))
assert accepts(pole,1) and accepts(pole,-1) and not accepts(pole,0)
assert Fraction(47,7)-2 == Fraction(33,40)*(Fraction(47,7)-1)
assert (1-Fraction(3,2))*(2-Fraction(3,2))<0
assert sy.expand((2+s)*(4-s)-(3-s)*(3+s)) == 2*s-1
print("PASS P188 native support, positive branch, pole and exact half-level witness")
q1,q2,p1,p2,D1,D2 = sy.symbols("q1 q2 p1 p2 D1 D2",positive=True)
i1,i2 = k*D1/p1,k*D2/p2
assert sy.cancel(p1*i1*D2-p2*i2*D1)==0
assert sy.cancel((p1*i1+p2*i2)/2-k*(D1+D2)/2)==0
assert sy.cancel((p1+p2)*(i1+i2)/4-k*(D1+D2)/2-
                 (p2-p1)*(i1-i2)/4)==0
print("PASS D1-01 pre-aggregation and average-product bias")
mb,mc,ref,ib,ic = sy.symbols('mb mc ref ib ic',positive=True)
assert sy.simplify((mb-ib)/(mc-ic)*(1+ib/(mb-ib))/(1+ic/(mc-ic))-mb/mc)==0
print("PASS D6-01 independent ion-to-material offsets")
with localcontext() as context:
    context.prec=80
    U=D('6.96e-10')
    source=D('2.4677830158e-12')
    grav=U*D(299792458)**2/6371000
    fb,ft,fa=map(D,['.07578968493613','.08297395816432','.08103071330590'])
    y=(-source*U/2).exp()-1
    nb,nt,na=[1+fi*y for fi in (fb,ft,fa)]
    near=-source*grav*(fb-ft)
    other=-source*grav*(fb-fa)
    far=near*(1+y)/(4*nb*nt)
    second=other*(1+y)/(4*nb*na)
    det=abs(near*second-far*other)
    price=det/sum(map(abs,[near,other,far,second]))
    assert D('2.4506e-38')<price<D('2.4508e-38')
    assert D('1.6687e-24')<abs((na/nt).ln())<D('1.6690e-24')
    print("PASS D2-02 nominal elemental two-site acceleration cost and log excursion",
          format(price,'.9E'),format(abs((na/nt).ln()),'.9E'))
