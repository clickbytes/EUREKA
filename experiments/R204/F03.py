"""R204/F03. Independent scalar and two-stream controls, using SI ratios."""
import sympy as s

E, M, c, gamma, G, Gdot = s.symbols("E M c gamma G Gdot", positive=True)
L = M*c**2/gamma - Gdot
assert s.simplify((L/(M*c**2) + gamma*Gdot/E).subs(E, gamma*M*c**2)-1/gamma) == 0
# Signed stationary measure and a crossing pair in units c = 1.
weights, points = (3,-1,-1), (0,-2,2)
assert sum(weights) == 1 and sum(w*x for w,x in zip(weights,points)) == 0
assert sum(w*x*x for w,x in zip(weights,points)) == -8
t = s.Symbol("t", real=True)
assert s.diff(t**2, t).subs(t,0) == 0
assert [s.limit(s.Abs(t)/t, t, 0, dir=d) for d in ("-", "+")] == [-1,1]
# At nonunit radius the old dot R/R² coefficient fails.
R, speed = s.Integer(2), s.Rational(2,5)
for u in (speed,-speed, s.Integer(1), s.Integer(-1)):
    I = (R + t*u)**2
    dr = s.diff(I,t).subs(t,0)/(2*R)
    assert dr == u
    assert 1-dr**2 == 1-u**2+(u-dr/R*R)**2
    assert u-dr/R**2*R != 0
assert 1-speed**2 == s.Rational(21,25)
# Strict convexity and the sign branch on 0 < b < 1.
z,k = s.symbols('z k', positive=True)
b = 1-k
f = 1+(s.sqrt(1+k**2*z**2)-1)/k
v = s.diff(f,z)
g = s.simplify(f-z*v)
rate = s.simplify(b+k*g)
assert s.simplify(v-k*z*rate) == 0
assert s.simplify(v**2+rate**2-1) == 0
assert s.simplify(s.diff(v,z)-k*rate**3) == 0
assert f.subs(k,1) == s.sqrt(1+z**2)
assert s.limit(f,k,0,dir='+') == 1
half = {k:s.Rational(1,2)}
assert g.subs(half).subs(z,2*s.sqrt(3)) == 0
signed = {**half,z:4*s.sqrt(2)}
assert rate.subs(signed) == s.Rational(1,3)
assert g.subs(signed) == -s.Rational(1,3)
assert (g**2+v**2).subs(signed) == 1
print("PASS F03 centroid sign, radius domain, crossing, causal deficit, norm branches")
