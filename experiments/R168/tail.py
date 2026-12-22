"""Exact controls for shrinking end layers."""
import sympy as s
d,y,a,t=s.symbols('d y a t',positive=True)
assert s.factor(1+2*d-1/(1-d)-d*(1-2*d)/(1-d))==0
for k in (3,4,5):
    q=s.expand(a**k*(s.chebyshevt(k,y/a)-s.chebyshevt(k,0)))
    assert q.coeff(y,k)==2**(k-1) and q.subs(y,0)==0
    assert s.simplify(q.diff(y).subs(y,a)-a**(k-1)*k**2)==0
assert s.simplify((2*t**3*s.sqrt(a/t**2)-1/(a/t**2))/t**2-2*s.sqrt(a)+1/a)==0
print("PASS spatial compression, endpoint slope and tail exponents")
