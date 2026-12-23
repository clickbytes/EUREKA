"""E-029. Exact conformal variation, shell response and fixed-source work."""
import sympy as s

A, a, b, mu, r, G, M = s.symbols('A a b mu r G M', positive=True)
Tj, d, alpha, S, H, J = s.symbols('Tj d alpha S H J', real=True)
Te = A**2 * A**2 * Tj
assert s.simplify(-A**4*Tj*A**2*s.diff(A**-2,A)*alpha*A/2 - alpha*Te)==0
for grad in (-d,d):
    assert (alpha*Te*grad + J*grad).subs(J,-alpha*Te)==0
# TC1 dimensionless mass slope H versus canonical alpha.
scale = s.sqrt(4*s.pi*G)
assert s.simplify(scale*(-H*scale*M/(4*s.pi*r)) + H*G*M/r)==0
D=s.symbols('D',positive=True)
def kernel(u,v):
    return s.integrate(s.exp(-mu*D),(D,s.Abs(u-v),u+v))/(8*s.pi*u*v)
assert kernel(a,b)==kernel(b,a)
K=kernel(a,a)
assert s.simplify(K-(1-s.exp(-2*mu*a))/(8*s.pi*mu*a**2))==0
pair=-alpha**2*(S**2*K+2*S*H*kernel(a,b)+H**2*kernel(b,b))/2
E=-alpha**2*S**2*K/2
assert s.simplify(pair.subs(H,0)-E)==0
assert s.simplify(pair.subs({H:-S,b:a}))==0
assert s.limit(E,mu,0,dir='+')==-alpha**2*S**2/(8*s.pi*a)
assert s.limit(E*a,a,0,dir='+')==-alpha**2*S**2/(8*s.pi)
inside=alpha*S*s.exp(-mu*a)*s.sinh(mu*r)/(4*s.pi*mu*r*a)
outside=alpha*S*s.exp(-mu*r)*s.sinh(mu*a)/(4*s.pi*mu*r*a)
def zero(y):
    assert s.simplify(y.rewrite(s.exp))==0
zero((outside-inside).subs(r,a))
plus,minus=[s.diff(y,r).subs(r,a) for y in (outside,inside)]
zero(plus-minus+alpha*S/(4*s.pi*a**2))
jump=(plus**2-minus**2)/2
zero(s.diff(E,a)-4*s.pi*a**2*jump)
zero(jump-alpha**2*S**2*(1-(1+mu*a)*s.exp(-2*mu*a))/(32*s.pi**2*mu*a**5))
assert s.limit(s.diff(E,a)/(4*s.pi*a**2),mu,0,dir='+')==alpha**2*S**2/(32*s.pi**2*a**4)
print("PASS F02 conformal variation, exchange, TC1 normalization, reciprocal self and cross terms, traction work and massless limit")
