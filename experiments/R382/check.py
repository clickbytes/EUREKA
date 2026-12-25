"""Finite echo and drift identities. Time is in seconds."""
import sympy as sp

h, L, R, M, width = sp.symbols("h L R M w", positive=True)
a, b, t, c, u, delta = sp.symbols("a b t c u delta", real=True)
send, receive = 2*h*(1-b), 2*h*(1+b)
assert sp.simplify((receive-send)/(receive+send)-b) == 0
assert sp.expand(send*receive-4*h*h*(1-b*b)) == 0
s = sp.sinh(c*h)/(c*h)
assert sp.limit(s,c,0) == 1
assert sp.simplify((sp.exp(c*h)-sp.exp(-c*h))/(2*c*h)-s.rewrite(sp.exp)) == 0
k = sp.symbols("k", real=True)
z = a+c*t+k
assert sp.simplify(z+delta-(R*z.subs(t,t-L)+L*z.subs(t,t+R))/(L+R)) == delta
assert sp.simplify(sp.expand_trig(sp.sinh(2*c))/(2*sp.sinh(c))-sp.cosh(c)) == 0
assert sp.cosh(sp.log(2)).rewrite(sp.exp).simplify() == sp.Rational(5,4)
f = sp.Function("f")(t)
assert (sp.log(f).diff(t,2) - f.diff(t,2)/f + (f.diff(t)/f)**2).simplify() == 0
assert sp.limit((M+M*M*h*h)*L*R/2,h,0) == M*L*R/2
print("PASS R382 finite slopes, affine cancellation, width bias, log curvature, point limit")
