"""Regular-branch square, three moment coordinates and exact aliases."""
import sympy as s

q,t,w = s.symbols('p t omega', positive=True)
regular=s.sin(w*t)/(w*t)
assert s.simplify(regular.diff(t,2)+2*regular.diff(t)/t+w**2*regular)==0
assert s.limit(regular,t,0)==1
assert s.limit(s.cos(w*t)/t,t,0,dir='+')==s.oo
print("PASS AY1 dynamics and finite origin")
z,zz,A,B,b=s.symbols('z zz A B b',real=True)
def f(x):
    x = s.sympify(x)
    return s.Matrix([x,x*(1-x),x*(1-4*x/3)**2,x*(1-x)*(1-2*x)**2])
for j,y in enumerate(f(s.sin(q)**2),1):
    assert s.expand(s.expand_trig(y-s.sin(j*q)**2/j**2)).subs(s.cos(q)**2,1-s.sin(q)**2).expand()==0
d=s.Matrix([[1,-1,0,0],[15,-24,9,0],[14,-28,18,-4]])
d=s.diag(1,s.Rational(1,16),s.Rational(1,16))*d
assert d*s.ones(4,1)==s.zeros(3,1) and d.rank()==3
assert (d*f(z)).applyfunc(s.expand)==s.Matrix([z**2,z**3,z**4])
print("PASS AY2 four raw square responses and three offset-free moments")
v=(d*(A*f(z)+B*f(zz))).applyfunc(s.expand)
assert s.factor(v[0]*v[2]-v[1]**2)==A*B*z**2*zz**2*(z-zz)**2
assert f(0)==s.zeros(4,1) and f(1)==s.Matrix([1,0,s.Rational(1,9),0])
assert s.cancel(A*z**2/z**2)==A
print("PASS AY3 positive mixture, nodes, endpoints and reconstruction")
record=f(s.Rational(1,4))+f(s.Rational(3,4))/9
assert record==s.Matrix([s.Rational(1,3),s.Rational(5,24),s.Rational(1,9),s.Rational(5,96)])
m=d*record
assert m==s.Matrix([s.Rational(1,8),s.Rational(1,16),s.Rational(5,128)])
assert m[0]*m[2]-m[1]**2==s.Rational(1,1024)
assert (s.pi/3)**2/(9*(s.pi/6)**2)==s.Rational(4,9)
print("PASS AY4 regular expanding pair, coefficient ratio and determinant",m[0]*m[2]-m[1]**2)
assert s.trigsimp(s.sin(s.pi-q)**2-s.sin(q)**2)==0
shift=s.Matrix([s.sin(j*s.pi/2)**2/j**2 for j in (2,3,4,5)])
assert (d*shift)[0]==-s.Rational(1,9)
assert s.simplify(d*(f(z)*A+f(z)*B+s.ones(4,1)*b)-d*(f(z)*(A+B)))==s.zeros(3,1)
print("PASS AY5 positive phase alias, identical mass and wrong time origin")
