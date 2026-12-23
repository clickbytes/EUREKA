"""E-042. Exact two-node laws, limits, derivative signs and signed remainder."""
import sympy as s
x,y,m,B,q = s.symbols("x y m B q",positive=True)
h = s.sqrt(1-x**2)
H = ((y-m)*h+(m-x)*h.subs(x,y))/(y-x)
a,b = (B*m-q)/(B-m),q/m
for lo,hi in ((a,B),(0,b)):
    weight = (m-lo)/(hi-lo)
    assert s.cancel((1-weight)*lo+weight*hi-m) == 0
    assert s.cancel((1-weight)*lo**2+weight*hi**2-q) == 0
    assert s.cancel((1-weight)*lo**3+weight*hi**3-(lo+hi)*q+lo*hi*m) == 0
assert s.simplify(h.diff(x,3)+3*x/(1-x**2)**s.Rational(5,2)) == 0
assert s.simplify(h.diff(x,4)+3*(1+4*x**2)/(1-x**2)**s.Rational(7,2)) == 0
hx,hy = H.diff(x),H.diff(y)
hm,hp,hB = [f.subs(x,u) for f,u in ((h,m),(h.diff(x),m),(h,B))]
def slope(l,r):
    return hy.subs({x:0,y:r})/m+hx.subs({x:l,y:B})/(B-m)
c = (1-hm+m*hp)/m**2-(hB-hm-hp*(B-m))/(B-m)**2
assert s.simplify(slope(m,m)-c) == 0
assert s.simplify(-slope(0,B)-(1-hB)**2/(B**2*hB)) == 0
# The two interior laws have distinct third moments and strict Taylor errors.
Q = s.Rational
case = {B:Q(4,5),m:Q(2,5),q:Q(1,5)}
assert a.subs(case) == Q(3,10) and b.subs(case) == Q(1,2)
assert (H.subs({x:0,y:b})-H.subs({x:a,y:B})).subs(case) > 0
for lo,hi in ((a,B),(0,b)):
    third = (lo+hi)*q-lo*hi*m
    center = hm+h.diff(x,2).subs(x,m)*(q-m**2)/2+h.diff(x,3).subs(x,m)*(third-3*m*q+2*m**3)/6
    R = (H.subs({x:lo,y:hi})-center).subs(case)
    radius = (-h.diff(x,4).subs(x,B)*B**2*(q-m**2)/24).subs(case)
    assert -radius < R < 0
assert ((a+B)*q-a*B*m-b*q).subs(case) > 0
# A reported q at most 1/10 cannot coexist with m at least 2/5.
assert Q(1,10) < Q(2,5)**2
print("PASS F05 moment laws, derivatives, two boundary coefficients, strict interior gap and rejected moments")
