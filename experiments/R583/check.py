"""Exact finite composition and reserve through the third time derivative."""
from fractions import Fraction as Q
import sympy as sp

p,q,z,h = sp.symbols("p q z h",positive=True)
F = (sp.log(1+p*z)-sp.log(1+q*z))/(p-q)
assert sp.cancel(F.diff(z)-1/((1+p*z)*(1+q*z)))==0
kernel = z/(1+h*z)
for i in range(1,4):
    assert sp.cancel(kernel.diff(z,i)-(-h)**(i-1)*sp.factorial(i)/(1+h*z)**(i+1))==0
assert sp.expand((1+h*z)**2-1-h*z*(2+h*z))==0
print("PASS CB1 finite varying material derivative and three kernel orders")
a,v = sp.symbols("a v",positive=True)
g,H = sp.Function("g")(v),sp.Function("H")
terms = [H(z).diff(z,i).subs(z,a*g) for i in range(1,4)]
assert sp.expand((H(a*g)/a).diff(v,3)-terms[0]*g.diff(v,3)
                 -3*a*terms[1]*g.diff(v)*g.diff(v,2)-a*a*terms[2]*g.diff(v)**3)==0
eps = Q(9,80000)
cost = Q(2,50)+6*eps+9*eps+3*eps**2+eps+Q(3,2)*eps*(2+2*eps)+4*eps**2
assert cost == Q(2,50)+19*eps+10*eps**2 < Q(1,20)
print("PASS CB2–CB3 normalized composition chain, full tilt ceiling",cost)
assert Q(21,20) < Q(47,50)*Q(9,8)
assert Q(99,100) > (Q(47,50)+Q(1,20))**2
assert Q(1,10)>cost
assert Q(1,10**9)<Q(1,10000)
print("PASS CB4–CB5 angular face, strength face and weak-signal nesting")
