"""E-484. Exact controls for approximation away from and near the vertex."""
import sympy as s
x, eps, L, m, d = s.symbols('x eps L m d', positive=True)
a, b = s.symbols('a b', real=True, nonzero=True)
u = s.Function('u')(x)
assert s.simplify(s.diff(s.sqrt(a*u+b),x) -
                  a*u.diff(x)/(2*s.sqrt(a*u+b))) == 0
assert s.simplify((1-s.sqrt(1-d/m**2))*(1+s.sqrt(1-d/m**2))-d/m**2) == 0
X = s.symbols('X', real=True)
root = s.sqrt(X**2+eps**2)
h = (X+root)/2
v = h.diff(X)
w = h**2
assert s.simplify(v-h/root) == 0
assert s.simplify(h*(h-X)-eps**2/4) == 0
assert s.simplify(4*w-w.diff(X)**2-eps**2*v*(1+v)) == 0
assert s.simplify(w.diff(X).subs(X,0)-eps/2) == 0
print("PASS Y1-Y3 chain, rationalized bound and near-vertex branch")
n = s.symbols('n', positive=True)
un = X**2+s.sin(n**2*X)/n**3
residual = 4*X*s.cos(n**2*X)/n+s.cos(n**2*X)**2/n**2-4*s.sin(n**2*X)/n**3
assert s.simplify(un.diff(X)**2-4*un-residual) == 0
assert s.simplify(un.diff(X,2)-2+n*s.sin(n**2*X)) == 0
print("PASS Y4 small residual and unbounded curvature")
points = [-1, -s.Rational(1,2), 0, s.Rational(1,2)]
weights = [-1,3,-3,1]
for j in range(3):
    assert sum(c*t**j for c,t in zip(weights,points)) == 0
gap = sum(c*max(0,t)**2 for c,t in zip(weights,points))/sum(map(abs,weights))
assert gap == s.Rational(1,32)
print("PASS Y5 lower bound against all quadratics in the limit",gap)
