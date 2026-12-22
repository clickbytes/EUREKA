"""Exact controls for paired order weights and the exceptional sequence."""
import sympy as s
y,t,D=s.symbols('y t D',real=True)
for k in (3,4,5):
    C=s.chebyshevt(k,y)-s.chebyshevt(k-2,y)
    assert C.expand().coeff(y,k)==2**(k-1)
    assert s.expand(C.diff(y)-2*(k-1)*s.chebyshevt(k-1,y)
                    -2*y*s.chebyshevu(k-2,y))==0
    def moment(j):
        return s.integrate(2*s.cos(k*t)*s.cos(t)**j/s.pi,(t,0,s.pi))
    assert moment(k)==s.Rational(1,2**(k-1))
    assert moment(k-2)==0
    assert s.diff(-2*s.sin(k*t)/(s.pi*k),t)==-2*s.cos(k*t)/s.pi
z,b=s.symbols("z b",real=True)
L=1/(1-z**2*b**2)
assert s.factor(L-(L-1)/z**2-(1-b**2)*L)==0
d=(1-z*z)/16
assert s.factor(1-z-5*d-(1-z)*(11-5*z)/16)==0
assert s.cancel((1-z**2)/d)==16
r=s.symbols('r',positive=True)
assert s.expand((1-r)/2+r/2)==s.Rational(1,2)
print("PASS adjacent Chebyshev derivatives, normalized moments, cusp kernel and tube budget")
