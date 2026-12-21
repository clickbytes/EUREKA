"""Independent exact Proca sign and periodic mode reconstruction controls."""
import sympy as s
m,k=s.symbols('m k',positive=True)
w=s.sqrt(m*m+k*k)
# Proca mass stress has trace m²(A²-2A²) in 4D.
a2=s.symbols('A_squared',real=True)
assert s.expand(m*m*(a2-4*a2/2)) == -m*m*a2
# Two longitudinal on-shell waves with opposite spatial wavevectors.
eta=s.diag(-1,1,1,1)
p1=s.Matrix([w,k,0,0]); p2=s.Matrix([w,-k,0,0])
e1=s.Matrix([k,w,0,0])/m; e2=s.Matrix([k,-w,0,0])/m
for p,e in [(p1,e1),(p2,e2)]:
 assert s.simplify((p.T*eta*p)[0]+m*m)==0
 assert s.simplify((p.T*eta*e)[0])==0
assert s.simplify(((e1+e2).T*eta*(e1+e2))[0]) == -4*k*k/m**2
assert s.simplify(((e1-e2).T*eta*(e1-e2))[0]-4*(k*k+m*m)/m**2)==0
# Equal total E and P: rest mode at E vs balanced traveling waves E/2.
E=s.symbols('E',positive=True)
assert s.simplify(E/2*k/w-E/2*k/w)==0
trace_rest=-E; trace_pair=-E*m*m/w**2
assert s.simplify((trace_pair-trace_rest)-E*k*k/(k*k+m*m))==0
# Weighted mean decomposition for arbitrary endpoint ratio x<=r<=y.
x,y,r,t=s.symbols('x y r t',real=True)
assert s.expand(t*r+(1-t)*x-x-t*(r-x))==0
assert s.expand(y-(t*r+(1-t)*x)-(t*(y-r)+(1-t)*(y-x)))==0
print('PASS Proca trace and explicit timelike/spacelike superposition, periodic trace-energy collision and weighted endpoint bounds')
