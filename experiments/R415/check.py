"""R415 inverse and matched polynomial witnesses."""
import sympy as s
y,l,z=s.symbols('y l z',positive=True)
b=y/(1-l+3*l*y)
F=4*l*(z+b*(z-1)**2/2)
h=z*F.diff(z)
K=1-F+h
G=4*K-h
D=G-z*G.diff(z)
assert K.subs(z,1)==1 and h.subs(z,1)==4*l
assert s.cancel((b*G/D).subs(z,1)-y)==0
d=l*b
assert s.cancel(d+y*(1-3*d)-b)==0
assert s.cancel(b.subs(y,s.Rational(1,3))-s.Rational(1,3))==0
for L,B,den,ratio in [(1,s.Rational(2,9),s.Rational(10,3),s.Rational(1,18)),(2,s.Rational(1,4),s.Rational(5,2),s.Rational(1,8))]:
    sub={y:s.Rational(1,5),l:s.Rational(L,4),z:1}
    assert [a.subs(sub) for a in (b,D,d)]==[B,den,ratio]
assert (s.Rational(1,8)-s.Rational(1,18))/2==s.Rational(5,144)
print("R415 PASS inverse, matched stresses and speeds, unequal readouts, precision and coincidence")
