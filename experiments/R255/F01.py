"""R255 F01 exact checks: Landau exponents and countermodels."""
import sympy as sp

t, m, h, a, b, c, s, u = sp.symbols("t m h a b c s u", positive=True)

# h = 0, t = -s: scaled limit -a u^2 + b u^4
lim = -a*u**2 + b*u**4
u0 = sp.sqrt(a/(2*b))
assert sp.simplify(sp.diff(lim, u).subs(u, u0)) == 0
assert sp.simplify(sp.diff(lim, u, 2).subs(u, u0) - 4*a) == 0          # chi^-1 = 4a|t|

# odd term C = c t: its effect in the scaled free energy vanishes
T = -s
f = a*T*m**2 + c*T*m**3 + b*m**4
assert sp.limit(f.subs(m, sp.sqrt(s)*u)/s**2 - lim, s, 0) == 0

# heat-capacity jump, even case
m0 = sp.sqrt(-a*t/(2*b))
tn = sp.Symbol("tn", negative=True)
g = (a*t*m**2 + b*m**4).subs(m, m0).subs(t, tn)
assert sp.simplify(sp.diff(g, tn, 2) + a**2/(2*b)) == 0

# C(0) != 0 would make m = 0 no minimum
f3 = m**3 + m**4
assert f3.subs(m, sp.Rational(-1, 10)) < 0

# QRT broken: m^6
f6 = -s*m**2 + m**6
root = (s/3)**sp.Rational(1, 4)
assert sp.simplify(sp.diff(f6, m).subs(m, root)) == 0                   # beta = 1/4
assert sp.simplify(sp.diff(f6, m, 2).subs(m, root) - 8*s) == 0          # gamma' = 1
assert sp.degree(sp.diff(m**6, m), m) == 5                              # delta = 5
gm = sp.simplify(f6.subs(m, root))
assert sp.simplify(gm/s**sp.Rational(3, 2) + 2/(3*sp.sqrt(3))) == 0     # alpha' = 1/2

# TLN broken: t^3 m^2
mm = sp.sqrt(s**3/2)
assert sp.simplify(sp.diff(-s**3*m**2 + m**4, m).subs(m, mm)) == 0       # beta = 3/2
assert sp.simplify(sp.diff(-s**3*m**2 + m**4, m, 2).subs(m, mm) - 4*s**3) == 0

# UMN broken
F = lambda tt, x: tt*x**2 + x**4*(x**2 - 1)**2
assert F(0, 0) == F(0, 1) == 0
e = sp.Rational(-1, 1000)
assert F(e, 1) == e and -e**2/4 > e                                      # outer well wins

# smoothness broken: m^8/(m^4+s^(3/2)), u = m^2
v, q, y = sp.symbols("u q y", positive=True)
g = -s*v + v**4/(v**2 + s**sp.Rational(3, 2))
assert sp.limit(g.subs(s, 0)/v**2, v, 0) == 1                            # f(0,m) = m^4
scaled = sp.cancel(g.subs({s: q**12, v: y*q**10})/q**22)
assert sp.limit(scaled, q, 0) == -y + y**4                               # beta = 5/12
assert 2 - sp.Rational(22, 12) == sp.Rational(1, 6)                      # alpha'

# odd C^4 term m|m|^(7/2): depth difference s^(9/4), not s^(5/2)
depth = 2*sp.sqrt(a*s/(2*b))**sp.Rational(9, 2)
assert sp.limit(depth/s**sp.Rational(9, 4), s, 0) != 0
assert sp.limit(depth/s**2, s, 0) == 0
assert sp.limit(depth/s**sp.Rational(5, 2), s, 0) == sp.oo

# NLT broken: m ~ (t/4)^(1/3)
w = sp.Symbol("w", positive=True)                                        # t = w^3
x = sp.Symbol("x")
eq = (2*w**3*(w*x) + 4*(w*x)**3 - w**3)/w**3
assert sp.expand(eq).subs(w, 0) == 4*x**3 - 1
# negative control: beta=1/2 does not solve the NLT-broken equation at leading order
assert sp.limit((2*w**3*w**sp.Rational(3, 2) + 4*w**sp.Rational(9, 2) - w**3)/w**3, w, 0) != 0
print("ok F01")
