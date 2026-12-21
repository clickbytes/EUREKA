"""Exact controls for response identities, no sampling."""
import sympy as s
z,a,C,D=s.symbols('z a C D', positive=True)
f=s.Function('f')(z)
P=f*(f-z*s.diff(f,z))
assert s.simplify(s.diff((f*f-1)/z**2,z)+2*(P-1)/z**3)==0
root=s.sqrt(1+C*z*z)
assert s.simplify(root*(root-z*s.diff(root,z)))==1
poly=1+C*z*z/2+D*z**4
assert s.expand(poly*(poly-z*s.diff(poly,z))).coeff(z,4)==-2*D-C*C/4
logf=1+s.log(s.cosh(z))
assert s.series(logf*(logf-z*s.diff(logf,z)),z,0,6)==1-z**4/12+s.Order(z**6)
print("PASS reciprocal product, integrated defect and quartic control")
v,U,J,c=s.symbols('v U J c', positive=True)
gamma=1/s.sqrt(1-v*v/c**2)
L=-U/gamma+J*v*v/(2*c*c)
p=s.diff(L,v)
H=v*p-L
g=-s.diff(L,U)
zero=lambda value:s.simplify(value)==0
assert zero(g*s.diff(H,U)-1)
assert zero(g-1/gamma)
assert zero(s.diff(p,v).subs(v,0)-(U+J)/c**2)
assert zero(H*v-c*c*p-J*v*(v*v/(2*c*c)-1))
assert zero(s.diff(p,v)-U*gamma**3/c**2-J/c**2)
print("PASS nonhomogeneous reciprocal countermodel and transport discrepancy")
b,boost=s.symbols('b boost', positive=True)
assert zero((b+(1-b)*boost)*(b+(1-b)/boost)-1-b*(1-b)*(boost+1/boost-2))
x,U0=s.symbols('x U0', positive=True)
momentum=s.Symbol('momentum',real=True)
mass_energy=U0+(1-b)*x
H=b*x+s.sqrt((c*momentum)**2+mass_energy**2)
# Curvature at rest on the positive mass-energy branch.
assert zero(s.diff(H,momentum,2).subs(momentum,0)*s.Abs(mass_energy)-c*c)
print("PASS pure-coupling reciprocity degeneracy and rest curvature")
A=s.Symbol('A',real=True)
g=s.sqrt(1+A*v*v)
K=-s.diff(g,v)
assert zero(-K*g/v-A)
assert zero(v*g+(c*c-v*v)*s.diff(g,v)-v*(1+c*c*A)/g)
curve=s.Function('curve')
assert zero(s.diff(v*curve(v)-s.Integral(curve(v),(v,0,v)),v)-v*s.diff(curve(v),v))
print("PASS reference-curve gauge and center-discrepancy derivative")
