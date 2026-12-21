"""A09 exact homogeneous material controls."""
import sympy as s

S,V,A,B,C,u,a,b,k,t = s.symbols('S V N1 N2 N3 u a b k t',positive=True)
X,Y,n = A+B,C,A+B+C
E = u*n+a*S**2/n+b*n**2/V
F = -k*X*Y/n
for energy in (E,E+F):
    assert s.factor(energy.xreplace({z:t*z for z in (S,V,A,B,C)})-t*energy)==0
    assert s.factor(s.diff(energy,S)-2*a*S/n)==0
    assert s.factor(s.diff(energy,V)+b*n**2/V**2)==0
    assert s.factor(s.diff(energy,A)-s.diff(energy,B))==0
assert F.subs(C,0)==F.subs({A:0,B:0})==0
assert s.simplify((F+k*n/4).subs(C,X))==0
assert s.factor(F-k*X**2/n+k*X)==0
x,y,dx,dy = s.symbols('x y dx dy',positive=True)
z = s.Matrix([dx,dy])
assert s.factor((z.T*s.hessian(x**2/y,(x,y))*z)[0]-2*(dx-x*dy/y)**2/y)==0
g = s.prod((x-c)**2 for c in (0,s.Rational(1,3),s.Rational(2,3),1))
for c in (0,s.Rational(1,3),s.Rational(2,3),1):
    assert g.subs(x,c)==s.diff(g,x).subs(x,c)==0
assert g.subs(x,s.Rational(1,2))>0
q = s.symbols('q',positive=True)
assert s.simplify(s.diff(q*g.subs(x,x/q),x)-s.diff(g,x).subs(x,x/q))==0
print('PASS extensive energy, P, T, affinity, convexity, pure and mixed anchors, exchange derivative')
