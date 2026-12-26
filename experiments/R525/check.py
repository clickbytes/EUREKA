"""E-482. Algebraic coupling and non-uniqueness witnesses."""
import sympy as sp

x, y, x0, a, b, d, lam = sp.symbols("x y x0 a b d lam", real=True)
f1, f2, h = sp.symbols("f1 f2 h", real=True)
u = sp.Function("u")(x)
g = u.diff(x)
F = lambda f: g*(h+f*g)
assert sp.cancel((F(f1)-F(f2))/(f1-f2)-g**2) == 0
assert sp.expand((g**2-a*u-b).diff(x) - g*(2*g.diff(x)-a)) == 0
quad = a*(x-x0)**2/4-b/a
assert sp.simplify(quad.diff(x)**2-a*quad-b) == 0
line = d*x+x0
assert line.diff(x)**2 == d**2
assert sp.diff(-b/a,x)**2 == sp.simplify(a*(-b/a)+b)
# A flat segment joined to the quadratic branch is C1 but not C2 for a != 0.
for n in (0,1):
    assert sp.simplify((quad+b/a).diff(x,n).subs(x,x0)) == 0
assert quad.diff(x,2) == a/2
print("PASS W1–W3, both slope signs, zero-gradient, line and plateau branches")

def norm2(expr):
    return sp.expand(expr.diff(x)**2+expr.diff(y)**2)


radial = a*(x**2+y**2)/4-b/a
assert sp.simplify(norm2(radial) - a*radial - b) == 0
assert sp.hessian(radial,(x,y)).det() == a**2/4
# A non-quadratic model locally satisfying the law on a tube about a circle.
R = sp.symbols("R", positive=True)
radius = sp.sqrt(x*x+y*y)
tube = a*(radius-R)**2/4-b/a
assert sp.simplify(norm2(tube)-a*tube-b) == 0
assert sp.simplify(tube.diff(y,2).subs(y,0).subs(x,R)) == 0
assert sp.simplify(tube.diff(y,2).subs(y,0).subs(x,2*R)) == a/4
perturbed = radial+lam*y**3
assert sp.expand((norm2(perturbed)-a*perturbed-b).subs(y,0)) == 0
assert sp.expand(norm2(perturbed)-a*perturbed-b) == 2*a*lam*y**3+9*lam**2*y**4
print("PASS W4 radial and nonquadratic tube, trajectory ambiguity")
extra = lam*sp.prod((x-j)**2 for j in (-1,0,2))
for j in (-1,0,2):
    assert extra.subs(x,j) == extra.diff(x).subs(x,j) == 0
assert extra.subs({x:1,lam:1}) == 4
assert sp.expand((quad+extra).diff(x)**2-a*(quad+extra)-b).coeff(x,10) == 36*lam**2
print("PASS W5 finite values and derivatives do not select a quadratic")
