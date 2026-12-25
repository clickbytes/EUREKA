"""Exact controls for E-372. The worldline measure and support are hand arguments."""
import sympy as s

f, C, w, e, A, rho, B = s.symbols('f C w e A rho B', positive=True)
Q, V, D, j = s.symbols('Q V D j', real=True)
L = -e*(f+w**2*Q**2/2)+V**2/(2*e)
W = f+(w**2*Q**2+(V/e)**2)/2
assert s.simplify(L.diff(e)+W) == 0
assert s.simplify(V*L.diff(V)-L-e*W) == 0
assert (W.diff(Q)*V+W.diff(V)*(-e**2*w**2*Q)).expand()==0  # constant lapse
# inverse metric diag(-a,b,1,1), parameter t, phi=A*t, dx/dt=v
a,b = s.symbols('a b', positive=True)
v = s.symbols('v', real=True)
ds = s.sqrt(1/a-v**2/b)
for H, target in [(A*s.sqrt(a),0), (B,1)]:
    trial = L.subs(e,H*ds)
    contraction = -2*(a*trial.diff(a)+b*trial.diff(b))
    assert s.simplify(contraction+target*H*ds*W.subs(e,H*ds))==0
    rest = trial.subs(v,0)
    assert s.simplify(rest.diff(a).subs(a,1)-target*B*W.subs(e,B)/2)==0
# homogeneous dynamical field and oscillator, fixed coordinate density
bulk = C*A**4 + rho*L.subs(e,A)
pi = bulk.diff(A)
assert s.simplify(pi-4*C*A**3+rho*W.subs(e,A))==0
assert s.simplify(A*pi+V*bulk.diff(V)-bulk-3*C*A**4)==0
# fixed j, D denotes independent on-shell weight
Astar = ((j+rho*D)/(4*C))**s.Rational(1,3)
assert s.simplify((3*C*Astar**4).diff(D)-rho*Astar)==0
print("PASS R417 F01-F05: lapse, energy, diagonal trace, rest stress, charge response")
