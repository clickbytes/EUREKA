"""Offset symmetry and the three possible transformed signs."""
import sympy as s

t, u, k = s.symbols("t u k", real=True)
a, Q = [s.Function(v)(t) for v in ("a", "Q")]
H = a.diff(t)/a
r = a**-3
assert s.expand(2*(a**6*Q).diff(t)-a**6*(12*H*Q+2*Q.diff(t))) == 0
assert s.simplify(r.diff(t)+3*H*r)==0
f = s.Function("f")(u)
def dt(expr):
    return expr.diff(t)+r*expr.diff(u)
assert s.simplify(dt(dt(f))+3*H*dt(f)+k*r**2*f-r**2*(f.diff(u,2)+k*f))==0
L = dt(dt(dt(f)))+9*H*dt(dt(f))+(3*H.diff(t)+18*H**2+4*k*r**2)*dt(f)
assert s.simplify(L-r**3*(f.diff(u,3)+4*k*f.diff(u)))==0
print("PASS AN1-AN2 constant shift and transformed proper-time equations")
B,D = s.symbols("B D", real=True)
R = s.sqrt(B**2+D**2)
G = s.Matrix([[R+B,D],[D,R-B]])
assert s.expand(G.det())==0 and G.trace()==2*R
v = s.Matrix([s.cos(u), s.sin(u)])
assert s.trigsimp((v.T*G*v)[0]-R-B*s.cos(2*u)-D*s.sin(2*u))==0
print("PASS AN3 phase-independent reconstruction matrix")
b,c = s.symbols("b c", real=True)
assert s.expand((b+c*u)**2-b**2-2*b*c*u-c**2*u**2)==0
assert s.expand((b*s.exp(u)+c*s.exp(-u))**2-b**2*s.exp(2*u)-c**2*s.exp(-2*u)-2*b*c)==0
assert s.diff(u,u,3)==0 and s.diff(u,u)!=0
assert s.diff(-s.exp(2*u),u,3)-4*s.diff(-s.exp(2*u),u)==0
print("PASS AN4 free and unstable controls including forbidden coefficients")
m,h = s.symbols("mu kappa", real=True)
assert s.expand(12*H*(m+h*r)+2*h*r.diff(t)-6*H*(2*m+h*r))==0
print("PASS AN5 density-law specialization")
