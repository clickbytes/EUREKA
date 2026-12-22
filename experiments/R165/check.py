"""R165 displaced tilt, finite derivative, and paired-average controls."""
import sympy as s
from sympy import Rational as Q
a,x,t,c,z=s.symbols('a x t c z',real=True)
u,f=s.symbols('u f')
assert s.expand((t-z*x/c)-a*x/c-(t-(a+z)*x/c))==0
assert s.expand(u+a*f+z*f-(u+(a+z)*f))==0
r=s.sqrt(1-a*a)
F=(1-a*a/2)/r
assert s.simplify(F.diff(a)-a**3/(2*r**3))==0
p,q=Q(4,5),Q(12,13)
j=Q(3,10)
assert j*F.diff(a).subs(a,q)==Q(1296,625)>Q(3,4)
def shift(b):
    return s.simplify(j*(F.subs(a,b)-1))
assert shift(p)==Q(1,25)<p/2
assert shift(q)==Q(48,325)<q/2
contrast=shift(q)-shift(p)
support=(p*(q-p)/2+(q-p))/2
assert support==Q(28,325) and contrast==Q(7,65)
assert contrast-support==Q(7,325)
assert (contrast-support)/4==Q(7,1300)
# Exceptional numerator cancellation leaves an unbounded slope.
assert s.limit(r.diff(a),a,1,dir='-')==-s.oo
print("PASS displaced tilt, singular slope and common-history contrast", contrast,"versus",support)
