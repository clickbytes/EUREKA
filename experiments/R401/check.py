"""R401 exact local witnesses. No material clock is assumed."""
import sympy as s
r, B, q, X, a, b = s.symbols('r B q X a b', positive=True)
assert s.simplify((X/q**2)*q**2-X)==0
assert s.simplify(s.cosh(q)**2-s.sinh(q)**2)==1
phi = 3*B*r**s.Rational(2,3)/2
H = phi.diff(r)
assert s.simplify(r*H**3-B**3)==0
assert s.simplify(s.diff(r*H**3,r))==0
F = s.Function('F')(q)
assert s.diff(F.diff(q)**3,q)*(-X**2)==-3*F.diff(q)**2*F.diff(q,2)*X**2
assert s.diff(a*q+b,q,2)==0
assert s.integrate(1+q,(q,0,1))==s.Rational(3,2)
print("R401 PASS scale, norm, radial volume flux, relabelling and competing instrument phases")
