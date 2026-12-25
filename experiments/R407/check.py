"""R407 longitudinal principal symbol and compatible static solution."""
import sympy as s
a,z,x,t,L,j=s.symbols('a z x t L j', positive=True)
# old variables p,q,w,r -> p,Q,w,R
M=s.Matrix([[0,s.Rational(1,3),-a/3,0],[1,0,0,0],[0,0,0,0],[0,1,-1,0]])
S=s.Matrix([[1,0,0,0],[0,1,-a,0],[0,0,1,0],[-3,0,0,1]])
B=S*M*S.inv()
assert B==s.Matrix([[0,s.Rational(1,3),0,0],[1,0,0,0],[0,0,0,0],[0,0,a-1,0]])
assert s.expand(B.charpoly(z).as_expr().subs(B.charpoly(z).gen,z)-z**2*(z**2-s.Rational(1,3)))==0
assert B.subs(a,1).rank()==2 and B.subs(a,2).rank()==3
w=s.sin(j*x/L)
Y=s.Matrix([0,a*w,w,(a-1)*t*w.diff(x)])
assert (Y.diff(t)-M*Y.diff(x)).applyfunc(s.expand)==s.zeros(4,1)
assert s.diff(-a*L*s.cos(j*x/L)/j,x)==a*w
print('R407 PASS longitudinal similarity, multiplicities, ranks, gradient and secular solution')
