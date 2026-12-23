"""E-026. Exact spherical Green, supported radiation shell and radial null."""
import sympy as s

r, a, mu, d, p, E, g, S = s.symbols('r a mu d p E g S', positive=True)
h = lambda x: s.sinh(x)/x
# Outside r>a, substitute distance d in the angular integral.
average = s.integrate(s.exp(-mu*d), (d, r-a, r+a))/(2*r*a)
assert s.simplify((average - s.exp(-mu*r)*h(mu*a)/r).rewrite(s.exp)) == 0
outer = g*S*s.exp(-mu*r)*h(mu*a)/(4*s.pi*r)
inner = g*S*s.exp(-mu*a)*h(mu*r)/(4*s.pi*a)
assert s.simplify((outer-inner).subs(r,a)) == 0
jump = (r**2*(outer-inner).diff(r)).subs(r,a)
assert s.simplify((jump + g*S/(4*s.pi)).rewrite(s.exp)) == 0
assert s.limit(outer,mu,0,dir='+') == g*S/(4*s.pi*r)
assert s.limit((outer*s.exp(mu*r)-g*S/(4*s.pi*r))/mu**2,mu,0,dir='+') == g*S*a**2/(24*s.pi*r)
V, area = 4*s.pi*a**3/3, 4*s.pi*a**2
sigma = p*a/2
assert s.expand(2*s.pi*a*sigma-s.pi*a**2*p) == 0
assert s.expand(3*p*V+area*sigma) == 6*s.pi*a**3*p
assert s.expand(-3*area*sigma + 6*s.pi*a**3*p) == 0
assert s.limit((-E*h(mu*2*a)+E*h(mu*a))/mu**2,mu,0,dir='+') == -E*a**2/2
# Radii i*L, inverse ranges log(2)/L, log(4)/L. Multiply each row by mu*L.
A = s.Matrix([[1]*4] + [[(s.Integer(k)**i-s.Integer(k)**-i)/(2*i)
                        for i in range(1,5)] for k in (2,4)])
v = s.Matrix([-120,209,-105,16])
baseline = 210*s.ones(4,1)
assert A[:,:3].det() == s.Rational(945,2048)
assert A*v == s.zeros(3,1) and min(baseline-v) > 0 and min(baseline+v) > 0
assert A*(baseline+v) == A*(baseline-v)
assert s.Matrix([1,4,9,16]).dot(v) != 0
print("PASS F04 Green normalization and jump, balanced shell, long-range contrast, exact positive radial aliases")
