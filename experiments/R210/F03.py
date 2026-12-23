"""R210/F03. Exact lab impulses, full-system moment and relaxed profile controls."""
import sympy as s

Q=s.Rational
def coast(first,second):
    # Signed lab photon momenta. c=1 and the target starts at rest.
    e=s.Integer(abs(first))
    u=10-e
    p=-first
    E=u-abs(second)
    P=p-second
    assert u>abs(p) and E>abs(P)
    r2=u**2-p**2
    v=p/u
    I=r2/u
    # Momentum moment derivative for target and first null ray.
    Gdot=p*v+e
    assert I+Gdot==10 and u*v+first==0
    return (E,P,E**2-P**2),v,s.sqrt(r2)/u,I
a=coast(1,-2)
b=coast(-2,1)
assert a[0]==b[0]==(7,1,48)
assert a[1]==-Q(1,9) and b[1]==Q(1,4)
assert a[2]**2-b[2]**2>0 and a[3]-b[3]==Q(25,18)
m=coast(1,-1)
n=coast(-1,1)
assert m[1]==-n[1]!=0 and m[2:]==n[2:] and m[0]==n[0]==(8,0,64)
for e in (5,6):
    assert (10-e)**2-e**2<=0
# SI relations for the reduced records, collinear extremizing profiles.
c,A,B,V=s.symbols('c A B V',positive=True)
x=s.symbols('x',real=True)
v=c**2*B/A
plus=(1+v/V)/2
assert s.simplify(A*V*(2*plus-1)/c**2-B)==0
lower=A*(1-V**2/c**2)
upper=A-c**2*B**2/A
assert s.simplify(upper-A*(1-v**2/c**2))==0
assert s.simplify((upper-lower).subs(B,V*A/c**2))==0
assert upper.subs(B,0)==lower.subs(V,0)==A
assert s.simplify(A*(1-(x*V**2+(1-x)*v**2)/c**2)-x*lower-(1-x)*upper)==0
assert (upper-lower).subs({A:4,c:1,B:3,V:Q(1,2)})<0
print("PASS F03 impulse orders, event shifts, symmetric reversal, null exclusion, G endpoint and interval")
