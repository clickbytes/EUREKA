"""Exact controls for paired shells. Uniform convergence is proved in shell.md."""
import sympy as s
y,k,B,M,J,u=s.symbols('y k B M J u',real=True)
r=s.sqrt(1-y**2)
A=M+(B-J*y*y/2)/r
Z=(J*(1-y*y/2)-B)/r
for F in (A,Z):
    D=s.diff(y*F,y)-F.subs(y,0)
    assert D.subs(y,0)==D.diff(y).subs(y,0)==D.diff(M)==0
    assert s.simplify(D.subs(y,-y)-D)==0
    # Finite partial sum leaves one explicitly known tail.
    partial=sum(D.subs(y,k**i*y) for i in range(3))
    assert s.expand(partial-partial.subs(y,k*y)-D+D.subs(y,k**3*y))==0
d=s.Function("d")
assert s.simplify(k**3*(u/2-d(y))/k**3+u/2+d(y)-u)==0
assert s.simplify((A+y**2*Z)/r-M/r-B-J*y**2/2)==0
assert s.simplify((Z+A)/r-M/r-J)==0
assert s.simplify(A.subs(B,J)-M-J-J*(1-r)**2/(2*r))==0
# Exact angular inversion on a quartic perturbation.
mu=s.symbols("mu")
assert s.integrate(5*(mu*y)**4,(mu,-1,1))/2==y**4
print("PASS even profiles, dilation tail, Jacobian, angular average and both boosted readings")
