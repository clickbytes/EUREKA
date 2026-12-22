"""Exact controls for multipole persistence and translated profiles."""
import sympy as s
B,J,b,z,c,t,T,R,X=s.symbols('B J b z c t T R X',real=True)
series=s.series((B-J*b**2/2)/s.sqrt(1-b**2),b,0,9).removeO().expand()
a2,a4=series.coeff(b,2),series.coeff(b,4)
assert s.expand(8*a4-6*a2-J)==s.expand(8*a4-4*a2-B)==0
for k in (2,4,6,8):
    l=k//2
    h=s.binomial(k,l)/2**k
    assert s.expand(series.coeff(b,k)-h*(B-J*l/(k-1)))==0
    assert s.expand(h*(J/2-J*l/(k-1))+h*J/(2*(k-1)))==0
    assert s.expand(s.chebyshevt(k,X/R)).coeff(X,k)==2**(k-1)/R**k
    assert s.expand(s.chebyshevt(k,c*t*T/(2*R))).coeff(t,k)==2**(k-1)*(c*T/(2*R))**k
    assert s.simplify(s.diff(z**(k+1)/(k+1),z)-z**k)==0
    assert s.integrate(s.sin(t)**k,(t,-s.pi/2,s.pi/2))/s.pi==h
n=s.Matrix(s.symbols('n:3'))
e=s.Matrix(s.symbols('e:3'))
assert s.expand((s.eye(3)+b*z*e*n.T).det()-1-b*z*n.dot(e))==0
assert s.simplify((1/(1-z**2*b**2)-1)/z**2-b**2/(1-z**2*b**2))==0
print("PASS multipoles, Chebyshev normalization, translation Jacobian and arcsine moments")
