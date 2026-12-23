"""Exact checks for the native lattice branch and the separate momentum model."""
import sympy as s

Q = s.Rational
a, d = s.symbols('a d', positive=True)  # a=cos(k), d=cos(theta)
den = 1-a**2*d**2
v2 = (1-a**2)*d**2/den
D2 = a**2*(1-d**2)/den
assert s.cancel(D2+v2/d**2-1) == 0
assert s.cancel(D2-a**2*(1-v2)) == 0
assert s.cancel(D2+v2-1+v2*(1-d**2)/d**2) == 0
# Signed central-branch inverse.
for sign in (-1,1):
    ck, sk = Q(3,5), sign*Q(4,5)
    ct, st = 15/s.sqrt(481), 16/s.sqrt(481)
    sw = s.sqrt(1-(ck*ct)**2)
    v,D = sk*ct/sw, ck*st/sw
    assert (v,D) == (sign*Q(3,5),Q(12,25))
    assert abs(v)/s.sqrt(1-D**2) == ct and v*st/(D*ct) == sk/ck
    R = (1+3*D)/4
    h = s.sqrt(1-v**2)
    assert (R-h)/(1-h) == -Q(19,20)
    assert (R-D)/(1-D) == Q(1,4)
# Small lambda. Match the cosine coefficient through fourth order.
p,m = s.symbols("p m", positive=True)
E = s.sqrt(p**2+m**2)
B = -p**2*m**2/(6*E)
assert s.expand(E**4/24-E*B-(p**4+m**4)/24-p**2*m**2/4) == 0
assert s.simplify(2*(p*s.diff(B,p)+m*s.diff(B,m))/E+p**2*m**2/E**2) == 0
# Same squared speed, distinct gaps. Responses vary at fixed speed unit.
u = Q(9,50)
assert s.sqrt(1-2*u) == Q(4,5)
assert s.sqrt(1-Q(25,18)*u) == s.sqrt(3)/2
# Two speeds at t=2 and b=1/4.
t = s.Symbol('t', positive=True)
u1,u2 = u,Q(8,25)
q1,q2 = [Q(3,4)*(1-s.sqrt(1-t*y)) for y in (u1,u2)]
rho = q1/q2
assert rho.subs(t,2) == Q(1,2)
assert (1-q1/(1-s.sqrt(1-t*u1))).simplify() == Q(1,4)
assert s.diff(rho,t).subs(t,2) < 0
# Unwrapped nonlinear model. At P=1 constant, all group speeds vanish.
rates = [m0/s.sqrt(1+m0**2) for m0 in (1,2)]
assert rates[0] != rates[1]
k = s.Symbol('k')
for P in (s.Integer(1),s.sin(k),2*k):
    H = s.sqrt(m**2+P**2)
    assert s.simplify(s.diff(H,k)**2-s.diff(P,k)**2*(1-s.diff(H,m)**2)) == 0
print("PASS F01 lattice inverse, species, negative bias, continuum, joint inverse, flat P")
