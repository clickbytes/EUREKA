"""Exact checks for R222/F02."""
import sympy as sp

t, x = sp.symbols('t x', real=True)
K, K2, mu, k, v = sp.symbols('K K2 mu k v', positive=True)

def zero(e):
    assert sp.simplify(e) == 0, sp.simplify(e)

g = 1/sp.sqrt(1 - K*v**2)
om = sp.sqrt((k**2 + mu**2)/K)
T = 2*sp.pi/om
rest = lambda s, y: sp.cos(om*s)*sp.cos(k*y)
s_ = sp.symbols('s', real=True)
boost = rest(g*(t - K*v*x), g*(x - v*t))
kg = lambda f, c: c*sp.diff(f, t, 2) - sp.diff(f, x, 2) + mu**2*f
zero(kg(rest(t, x), K))
zero(kg(boost, K))
# translation by Lambda a = (gamma T, gamma v T)
S = g*(t - K*v*x)          # rest-frame time of the boosted point
Y = g*(x - v*t)            # rest-frame position
move = {t: t + g*T, x: x + g*v*T}
zero(S.subs(move, simultaneous=True) - S - T)
zero(Y.subs(move, simultaneous=True) - Y)
zero(sp.cos(om*(s_ + T)) - sp.cos(om*s_))
# negative control: a sector with another constant is not mapped to solutions
res = sp.simplify(kg(boost, K2) - (K2/K)*0)
pt = {K: 1, K2: 2, mu: 1, k: 1, v: sp.Rational(3, 5), t: 0, x: 0}
assert sp.simplify(res.subs(pt)) != 0

# K<0 shortens the period
assert (1/sp.sqrt(1 + sp.Rational(9, 25))) < 1

# preparation: a kick changes J and, for an anharmonic clock, the rate ratio
J, w, b, eps, th = sp.symbols('J w b eps theta')
A = w*J + b*J**2/2
J1 = J - eps*sp.cos(th)          # J jump from delta(t)(eps sin(theta) - dP X)
X_, dP = sp.symbols('X dP')
kick = eps*sp.sin(th) - dP*X_
zero(-sp.diff(kick, th) - (J1 - J))
zero(-sp.diff(kick, X_) - dP)    # momentum jump: the clock is set in motion
ratio = sp.diff(A, J).subs(J, J1)/sp.diff(A, J)
assert sp.simplify(ratio - 1) != 0
zero(ratio.subs(b, 0) - 1)
print('F02 ok')
