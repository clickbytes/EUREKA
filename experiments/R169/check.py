"""Exact controls for fixed-q inversion and the local two-beat fold."""
import sympy as s
from sympy import Rational as Q
U,J,v,q,x,z,a=s.symbols('U J v q x z a',real=True)
r=s.sqrt(1-v**2)
K=(1-r)**2/2
L=-U*r-J*K
assert s.simplify(L.diff(v)-v*((U-J)/r+J))==0
assert s.simplify(L.diff(v,2)-(U-J)/r**3-J)==0
assert s.simplify((q*v-L).diff(J)-K)==0
assert s.simplify((v*L.diff(v)-L).diff(J)-(1-1/r+v**2/2))==0
beta=z-(1-a)*z**3/2
momentum=v*((1-a)/r+a)
assert s.series(momentum.subs(v,beta),z,0,5).removeO().expand()==z
series=s.series(K.subs(v,beta),z,0,8).removeO().expand()
assert s.expand(series-z**4/8*(1+(2*a-Q(3,2))*z**2))==0
y=Q(3,2)+16*(x-Q(3,4))
assert s.expand((y-Q(3,2))/4-(2*x-Q(3,2))-2*(x-Q(3,4)))==0
m=s.symbols('m')
assert s.series(16*(1+4*m*z**2)/(1+m*z**2),z,0,4).removeO()==16+48*m*z**2
first={U:Q(81,70),J:0,v:Q(4,5)}
second={U:Q(151,70),J:Q(1,2),v:Q(3,5)}
H=v*L.diff(v)-L
assert L.diff(v).subs(first)==L.diff(v).subs(second)==Q(54,35)
assert H.subs(second)-H.subs(first)==Q(513,700)
assert L.subs({**first,v:Q(3,5)})-L.subs(second)==Q(81,100)
assert K.subs(first)-K.subs(second)==Q(3,50)
assert s.simplify(a+(1-a)*r-r-a*K-a*v**2/2)==0
print("PASS conjugate signs, fold coefficients, calibrated endpoint witness and clock difference")
