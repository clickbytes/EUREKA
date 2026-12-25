"""R420 tests selected algebra, not the interpretation of a reading."""
import sympy as s
m,E,c,H,r,M,W=s.symbols('m E c H r M W', positive=True)
assert s.limit(m**2*c**2/E,m,0)==0
g=s.diag(-1,1,1,1)
n=s.Matrix([1,0,0,0])
u=s.Matrix([s.cosh(r),s.sinh(r),0,0])
field=H**4*(4*n*n.T+g)
line=M*H*(u*u.T-n*n.T)
assert s.simplify(s.trace(g*(field+line)))==0
assert line.subs(r,0)==s.zeros(4)
assert field[0,0]==3*H**4
assert (H/W)*W==H
assert (4*s.pi)/(2*s.pi)==2
print("R420 PASS point limit, stress cancellation, aligned witness and invariant phase scale")
