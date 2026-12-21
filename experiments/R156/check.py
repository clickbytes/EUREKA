"""Exact controls for R156. Run from repository root with assertions enabled."""
import sympy as s

near, far, R, n, f, e = s.symbols('near far R n f e')
def predict(a, b):
    return R*a + (1-R)*b

assert s.expand(predict(near+e, far+e)-predict(near, far)) == e
assert s.diff(predict(1-n, f), R) == 1-n-f
assert s.diff(predict(1+n, -f), R) == 1+n+f
# Re-isolate D at w=.001 without rounded reference values.
t = s.Symbol('t')
a, b, c, d = [s.Rational(i,1000) for i in (1001,3999,999,2001)]
def pair(x, y, j, k):
    return (1-t*x)*(1-t*y)*(k/y-j/x-t*(k-j))/(y-x)
F = s.Poly(pair(a,b,5,32)-pair(c,d,8,18),t)
roots = F.intervals(inf=-s.Rational(1,50),sup=s.Rational(9,100),eps=s.Rational(1,10**16))
assert len(roots)==2 and all(m==1 for _,m in roots)
def rest(T):
    u = b*(1-a*T)/(a*(1-b*T))
    y = s.Rational(32,5)
    return u*(1+2*(y-u)/(u*u-y))/(u-1)
(l,L),(h,H) = [i for i,_ in roots]
def threshold(x,y):
    return (x-y)/(2*(x+y))
low, high = threshold(rest(L),rest(h)), threshold(rest(l),rest(H))
assert s.Rational('.01002')<low<=high<s.Rational('.01004')
print('PASS equal-error threshold',float(low),float(high))
z = s.Symbol('z',positive=True)
v = z/s.sqrt(1+z*z)
assert s.simplify(s.diff(v,z)-(1+z*z)**(-s.Rational(3,2)))==0
assert s.limit(v.subs(z,2*z)-v,z,s.oo)==0
G = s.Matrix([[-1,1,0,0],[0,-1,1,0]])
assert G.rank()==2 and G*s.Matrix([0,0,0,1])==s.zeros(2,1)
assert G[0,:]+G[1,:]==s.Matrix([[-1,0,1,0]])
weight = 30*t**2*(1-t)**2
assert s.integrate(weight,(t,0,1))==1
assert s.integrate(t**2*s.diff(weight,t,2),(t,0,1))==2
assert s.integrate(s.diff(weight,t,2)**2,(t,0,1))==720
vboost=s.Matrix([1,3])/4
assert s.Matrix([[4,0]])*vboost==s.ones(1,1)
assert s.Matrix([[3,-1]])*vboost==s.zeros(1,1)
print('PASS saturation, graph, weak stress and boost projections')
