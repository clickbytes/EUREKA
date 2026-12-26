"""E-483. Algebraic controls for the global Euclidean classification."""
import sympy as s
a,b,t = s.symbols('a b t', real=True, nonzero=True)
p,q,r = s.symbols('p q r', real=True)
x = s.Matrix([p,q,r])
origin = s.Matrix([1,-3,2])
v = s.Matrix([1,2,-1])
I = s.eye(3)
P = v*v.T/v.dot(v)
for proj in [s.zeros(3), P, I-P, I]:
    assert proj == proj.T and proj*proj == proj
    w = (proj*(x-origin)).dot(proj*(x-origin))
    u = a*w/4-b/a
    g = s.Matrix([u.diff(z) for z in x])
    assert s.simplify(g.dot(g)-a*u-b) == 0
    assert s.hessian(u,tuple(x)) == a*proj/2
    assert s.simplify(4*(a*u+b)/a**2-w) == 0
    assert s.simplify(s.trace(s.hessian(u,tuple(x)))-a*proj.rank()/2) == 0
print("PASS X1 projection ranks 0 through 3, either sign")
w = s.Function('w')(p,q,r)
dw = s.Matrix([w.diff(z) for z in x])
normal = dw/(2*s.sqrt(w))
assert s.simplify(normal.dot(normal)-dw.dot(dw)/(4*w)) == 0
distance = s.Function('d')(p,q,r)
n = s.Matrix([distance.diff(z) for z in x])
assert s.Matrix([n.dot(n).diff(z)/2 for z in x]) == s.hessian(distance,tuple(x))*n
# Point on a normal ray t e1 and competitor at (p,q,r) relative to footpoint 0.
assert s.expand((t-p)**2+q**2+r**2-t**2 - (x.dot(x)-2*t*p)) == 0
print("PASS X2-X3 unit transformation, characteristic and support algebra")
# Zero slope and loss of regularity at a half-space boundary.
linear = v.dot(x-origin)
assert s.Matrix([linear.diff(z) for z in x]).dot(v) == 6
for branch in (s.Integer(0),p**2):
    assert branch.diff(p)**2 == 4*branch
    assert branch.subs(p,0)==branch.diff(p).subs(p,0)==0
assert (p**2).diff(p,2) == 2
print("PASS X4-X5 affine control and incompatible one-sided curvatures")
