"""R208/F04. Exact slope, curvature, phase and lattice calibration controls."""
import sympy as s

p,b,v=s.symbols("p b v",real=True)
M,c,d=s.symbols("M c d",positive=True)
Mp=M+(1-b)*d
E=s.sqrt((p*c)**2+M**2)
Ep=E.subs(M,Mp)
assert s.expand(Ep**2-E**2-(1-b)*d*(M+Mp))==0
assert s.simplify(s.diff(E,M,3)+3*M*(p*c)**2/E**5)==0
assert s.simplify(s.diff(E,p,2)-c**2*M**2/E**3)==0
gap=b*d+Ep-E
assert gap.subs(b,1)==d
assert s.diff(gap,p).subs(p,0)==0
assert s.simplify(s.diff(gap,p,2).subs({p:0,b:0})+c**2*d/(M*(M+d)))==0
gamma=1/s.sqrt(1-v**2/c**2)
assert s.simplify((b*d+gamma*(Mp-M)*(1-v**2/c**2))/d-b-(1-b)/gamma)==0
Q=s.Rational
# U0=3, x=0, b=1/2, d=2, pc=3, energies 3 sqrt2 and 5.
example={M:3,p:3/c,d:2,b:Q(1,2)}
assert s.simplify((gap/d).subs(example))==3-3*s.sqrt(2)/2
assert s.simplify((s.diff(gap,p)/c).subs(example))==Q(3,5)-1/s.sqrt(2)
assert (b+(1-b)/gamma).subs({v:3*c/5,b:Q(1,2)})==Q(9,10)
assert (b+(1-b)*gamma).subs({v:3*c/5,b:Q(1,2)})==Q(9,8)
# On the central lattice branch D²=1−v² sec²(theta), sin(k)=v tan(theta)/h.
C=s.Symbol('C',positive=True)
h2=1-v**2
sin2=v**2*(1-C**2)/(C**2*h2)
assert s.cancel((1-sin2)*h2-(1-v**2/C**2))==0
assert sin2.subs({v:Q(3,5),C:Q(3,5)})==1
assert sin2.subs(v,0)==0
assert (1-v**2/C**2).subs({v:Q(3,5),C:Q(3,4)})==Q(9,25)
D=s.Symbol("D",positive=True)
R=b+(1-b)*D
assert s.cancel((R-D)/(1-D)-b)==0
# For fixed positive increment and nonzero speed, R=1 never fits exactly.
assert s.solve(R-1,b)==[1]
assert (1-Q(1,5)/Q(4,15))==Q(1,4)
print("PASS F04 fixed p, matched speed, curvature, zero slope, lattice domain and share")
