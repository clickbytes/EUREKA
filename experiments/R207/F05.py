"""E-027. Exact form factors, total stress, potential, cap and contrast."""
import sympy as s

x, t, p, a, r, G, E, Ei, Es = s.symbols("x t p a r G E Ei Es", positive=True)
h = s.sinh(x)/x
f = 3*(x*s.cosh(x)-s.sinh(x))/x**3
assert s.simplify(3*s.integrate(t*s.sinh(x*t)/x,(t,0,1))-f) == 0
assert s.series(h-f,x,0,6).removeO() == x**2/15+x**4/210
assert s.simplify(s.diff(x*s.cosh(x)-s.sinh(x),x)-x*s.sinh(x)) == 0
assert s.limit((2*x*s.exp(-x)*(h-f)).rewrite(s.exp),x,s.oo) == 1
V = 4*s.pi*a**3/3
trace = (-Ei+3*p*V)*f+(-Es-3*p*V)*h
assert s.simplify(s.limit(trace,x,0,dir='+')+Ei+Es) == 0
assert s.simplify(trace.diff(p)-3*V*(f-h)) == 0
assert s.simplify(trace.subs(p,Ei/(3*V))-trace.subs(p,0)-Ei*(f-h)) == 0
inside = -4*s.pi*G*(Ei/V+3*p)*(a**2/2-r**2/6)-G*(Es-3*p*V)/a
outside = -G*((Ei+3*p*V)+(Es-3*p*V))/r
assert outside.diff(p) == 0
assert s.simplify((inside-outside).subs(r,a)) == 0
assert s.simplify(inside.diff(p)-2*s.pi*G*(r**2-a**2)) == 0
jump = (outside-inside).diff(r).subs(r,a)
assert s.simplify(jump-G*(Es-3*p*V)/a**2) == 0
# Interior fraction z, normalized pressure t=pV/E.
z = s.symbols("z", nonnegative=True)
opt = s.solve(z-2*(1-z)/3,z)[0]
assert opt == s.Rational(2,5)
assert s.simplify(trace.subs({Ei:z*E,Es:(1-z)*E,p:t*E/V})/E + h - (z-3*t)*(h-f)) == 0
assert 3*opt == s.Rational(6,5)
assert 1-(opt-3*opt) == s.Rational(9,5)
assert s.simplify(trace.subs({Ei:opt*E,Es:(1-opt)*E,p:opt*E/V}) + E*h + 4*E*(h-f)/5) == 0
print("PASS F05 normalized charges, metric and jump, matched DEC optimum, split-change obstruction")
