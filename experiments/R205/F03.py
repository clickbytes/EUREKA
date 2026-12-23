"""Exact controls for two-origin calibration and static mass dynamics."""
import sympy as s

Q = s.Rational
a,b,d,e,x,y = s.symbols("a b d e x y", positive=True)
r = (a+b*x)/(d+e*x)
f = b*x/(a+b*x)
g = e*x/(d+e*x)
assert s.cancel((a-r*d)/(r*e-b)-x)==0
assert s.cancel(s.diff(r,x)-(b*d-a*e)/(d+e*x)**2)==0
assert s.cancel(x*s.diff(r,x)/r-f+g)==0
assert s.cancel(x*s.diff(f,x)-f*(1-f))==0
assert s.cancel(r.subs(x,y)/r-1-(b*d-a*e)*(y-x)/((a+b*x)*(d+e*y)))==0
assert s.cancel(r.subs({a:2*d,b:2*e}))==2
assert r.subs({a:1,b:0,d:0,e:1})==1/x
assert r.subs({a:1,b:2,d:1,e:1,x:2})==Q(5,3)
# Differentiate L, then take the total lab derivative of canonical momentum.
M,Ms,c,v,A = s.symbols("M M_s c v A", positive=True)
L=-M*c**2*s.sqrt(1-v**2/c**2)
P=s.diff(L,v)
el=s.diff(P,M)*Ms*v+s.diff(P,v)*A-s.diff(L,M)*Ms
assert s.simplify(el.subs(A,-(c**2-v**2)*Ms/M))==0
assert s.simplify(v*P-L-M*c**2/s.sqrt(1-v**2/c**2))==0
assert (-(1-v**2)).subs(v,Q(3,5))+1==Q(9,25)
assert (Q(4,5)*2-Q(1,5))/(2-1)==Q(7,5)
# Closed kinetic-energy controls with c = 1.
def rate(mass, K, share):
    return share+(1-share)*Q(mass,mass+K)
def ratio(K,share):
    return rate(1,K,share)/rate(2,K,share)
for share, target in [(0,Q(5,6)),(Q(3,10),Q(2185,2262)),(1,1)]:
    assert ratio(3,share)/ratio(1,share)==target
    assert rate(1,1,share)==rate(2,2,share)
print("PASS F03 inverse, proportional and pure scales, contrast, static action, energy controls")
