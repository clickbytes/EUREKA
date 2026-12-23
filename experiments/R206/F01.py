"""R206/F01. Exact local inertial, first-order optical and calibration identities."""
import sympy as s

c, m, omega, dtau, v = s.symbols('c m Omega dtau v', positive=True)
h0, hx = s.symbols('h0 hx', real=True)
metric = s.diag(-1,1)
gamma = 1/s.sqrt(1-v**2/c**2)
u = gamma*s.Matrix([c,v])
Pi = metric+u*u.T/c**2
grad = s.Matrix([h0,hx])
A = -c**2*Pi*grad
assert s.simplify(Pi*metric*u)==s.zeros(2,1)
assert s.simplify(m*A+m*u*(u.dot(grad))+m*c**2*metric*grad)==s.zeros(2,1)
assert s.simplify(A[1].subs(h0,0)/gamma**4+(c**2-v**2)*hx)==0
assert s.expand(-(m*omega)*c**2*dtau+m*c**2*(omega*dtau))==0
# Two-origin cancellation when both gradients belong to the same event.
lam,H,a,b,d,e = s.symbols('Lambda H a b d e', positive=True)
ratio = (a*lam+b*H)/(d*lam+e*H)
df = b*H/(a*lam+b*H)-e*H/(d*lam+e*H)
assert s.simplify(H*s.diff(s.log(ratio),H)-df)==0
assert s.simplify(lam*s.diff(s.log(ratio),lam)+df)==0
assert s.cancel(df.subs({a:3,b:2,d:6,e:4}))==0
assert s.Rational(4,5)-s.Rational(1,5)==s.Rational(3,5)
# Independent potentials scaled together by epsilon for first-order coefficients.
eps, um, us, z, f = s.symbols('epsilon U_m U_s z f', real=True)
g00 = -(1-2*eps*us)*(1-2*eps*um)
gii = (1-2*eps*us)*(1+2*eps*um)
assert s.diff(g00,eps).subs(eps,0)==2*(um+us)
assert s.diff(gii,eps).subs(eps,0)==2*(um-us)
assert s.simplify(s.diff(s.sqrt(-gii/g00),eps).subs(eps,0)-2*um)==0
B,G,M,D,L,S = s.symbols('B G M D L S',positive=True)
deflection = 4*(1-f)*G*M/(B*c**2)
primitive = deflection*z/(2*s.sqrt(B**2+z**2))
index = 1+2*(1-f)*G*M/(c**2*s.sqrt(B**2+z**2))
assert s.simplify(s.diff(primitive,z)+s.diff(index,B))==0
assert s.simplify(s.limit(primitive,z,s.oo)-s.limit(primitive,z,-s.oo)-deflection)==0
assert deflection.subs(f,1)==0 and deflection.subs(f,0)==4*G*M/(B*c**2)
assert s.Matrix([[1,1],[1,0]]).det()==-1
data = s.Matrix([D*S,L*S*(1-f)])
assert data.jacobian([S,f]).det()==-D*L*S
assert s.cancel(1-data[1]*D/(data[0]*L)-f)==0
assert data.subs({S:2,D:1,L:1,f:0})==data.subs({S:2,D:1,L:2,f:s.Rational(1,2)})
print("PASS F01 orthogonality, momentum, conformal action, composition, optical sign, rank")
