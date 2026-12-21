"""R118 analytic controls, independently substituted branches and error tests."""
import sympy as s

x, a, u = s.symbols("x a u", positive=True)
root = s.sqrt(1+x*x)
tangent = (1+a*x)/s.sqrt(1+a*a)


def residual(y):
    p = s.diff(y, x)
    return s.factor(p*p+(y-x*p)**2-1)


for branch in (s.Integer(1), root, tangent):
    assert residual(branch) == 0
for n in (0, 1):
    assert s.simplify(s.diff(root-tangent, x, n).subs(x, a)) == 0
assert s.simplify(s.diff(root-tangent, x, 2).subs(x, a)-(1+a*a)**(-s.Rational(3, 2))) == 0
assert s.limit(s.diff(root, x), x, s.oo) == 1
assert s.diff(tangent, x) == a/s.sqrt(1+a*a)
print("PASS exact norm, C1 join, C2 obstruction and limiting slopes")
delayed = root.subs(x, x-a)
assert residual(delayed).subs({a: 1, x: 2}) == -s.Rational(1, 2)
scaled = s.sqrt(1+u*u*x*x)
assert s.simplify(residual(scaled)-(u*u-1)*u*u*x*x/(1+u*u*x*x)) == 0
assert s.limit((root-scaled)/x, x, s.oo) == 1-u
print("PASS delayed-onset failure, scaled-root residual and asymptotic gap")
for d in (s.Rational(101, 100), s.Rational(99, 100)):
    y = 1-d+s.sqrt(x*x+d*d)
    p = s.diff(y, x)
    r = y-x*p
    t = d/s.sqrt(x*x+d*d)
    assert s.limit(p, x, s.oo) == 1
    assert s.limit(r, x, s.oo) == 1-d
    assert s.simplify(residual(y)-(d-1)*(t-1)*((d+1)*t+1-d)) == 0
    for point in (0, 1, 10, 1000, 10**6):
        assert abs(residual(y).subs(x, point)) <= 2*abs(d-1)
        assert abs((root-y).subs(x, point)) <= s.sqrt(2*abs(d-1))
    assert (r.subs(x, 1000) < 0) == s.sympify(d > 1)
print("PASS ten independent shifted-root samples and both response signs")
