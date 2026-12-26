"""Exact controls for two single-square finite clock laws."""
from fractions import Fraction as Q
import sympy as sp

p, q, z, S, h, x, A, B = sp.symbols("p q z S h x A B", real=True)
w, t, W, tc = sp.symbols("w t W tc", positive=True)
F = sp.log(1+p*z)-sp.log(1+q*z)
delta = p-q
assert sp.cancel(F.diff(z)-delta/((1+p*z)*(1+q*z))) == 0
carrier = (tc/t)**2 * sp.sin(w*t)**2 / (2*(w/W)**2)
assert sp.simplify(2*A*(w/W)**2/(w*tc)**2 * carrier
                   - A*(sp.sin(w*t)/(w*t))**2) == 0
print("PASS CD1 raw finite share derivative and dimensionless square conversion")

L = F.subs(z,sp.exp(S)-1)
assert sp.simplify(L.diff(S) - (p*sp.exp(S)/(1-p+p*sp.exp(S))
                                  - q*sp.exp(S)/(1-q+q*sp.exp(S)))) == 0
gap = L - F.subs(z,S)
for order,expected in enumerate((0,0,delta)):
    assert sp.simplify(gap.diff(S,order).subs(S,0)-expected) == 0
assert sp.simplify((S**2/2-S+sp.log(1+S)).diff(S)-S**2/(1+S)) == 0
assert F.subs(q,p) == 0
assert F.subs(z,0) == 0
assert sp.simplify(gap.subs({p:1,q:0}).diff(S)-S/(1+S)) == 0
print("PASS CD2 second-order gap, running fractions, pure and dark limits")

phase = sp.sin(w*t)/(w*t)
assert sp.simplify(phase.diff(t,2)+2*phase.diff(t)/t+w**2*phase) == 0
assert sp.limit(phase,t,0)==1
assert sp.simplify(phase.subs(t,sp.pi/w))==0
assert sp.simplify(phase.diff(t).subs(t,sp.pi/w)+w/sp.pi)==0
jet = sp.series(A*h-(sp.exp(B*h)-1),h,0,3).removeO().expand()
assert jet.coeff(h,1) == A-B and jet.coeff(h,2) == -B**2/2
u,v,r,b,c = sp.symbols("u v r b c", real=True)
assert sp.expand((1-r)*(b+c*u)+r*(b+c*v)-(b+c*((1-r)*u+r*v)))==0
assert Q(1,2)-2*(2*Q(1,32)) == Q(3,8)
print("PASS CD3 regular ODE, first node, strength obstruction and finite contrast cost")

e1,e2 = sp.symbols("e1 e2", positive=True)
z1,z2 = sp.symbols("z1 z2", real=True)
report = z1+(z2-z1)*e1/(e1+e2)
assert sp.cancel((report-z1)/e1-(z2-report)/e2)==0
assert Q(1,10**6)**2/2 == 2*Q("2.5e-13")
# A log after averaging a positive ratio and an arithmetic log respond
# differently even though both obey the same supremum perturbation cost.
for ratio in (sp.Integer(2),sp.Integer(3)):
    assert sp.simplify(sp.log((1+ratio**2)/2)-sp.log(ratio)) > 0
    assert sp.simplify(sp.log((1+ratio**2)*sp.exp(b)/2)
                       - b - sp.log((1+ratio**2)/2)) == 0
print("PASS CD4 closed two-sided overlap, exact level scale and shifted gate factor")

assert sp.simplify(F+F.xreplace({p:q,q:p})) == 0
raw=sp.symbols("raw", positive=True)
z_recovered=(raw-1)/(p-q*raw)
assert sp.cancel(z_recovered.subs(raw,(1+p*z)/(1+q*z))-z)==0
assert sp.simplify(sp.log(1+(sp.exp(S)-1))-S)==0
assert sp.cancel(F.diff(z).subs({p:0,q:1})+1/(1+z))==0
print("PASS CD5 latent reparameterization, swapped shares and negative response")
