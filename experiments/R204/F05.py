"""E-012. Exact SI identities for the singular TOV control only."""
import sympy as s

G, c, r, R, w = s.symbols("G c r R w", positive=True)
a = s.symbols("a", positive=True)
D = 1+6*w+w**2
assert s.expand(2*w*(1-2*a) - (1+w)**2*a) == 2*w - a - 6*a*w - a*w**2
alpha = 2*w/D
chi = 2*alpha
assert s.cancel(1-chi - (1+w)**2/D) == 0
assert s.cancel(1-2*chi - (1-w)**2/D) == 0
m = alpha*r*c**2/G
eps = alpha*c**4/(4*s.pi*G*r**2)
P = w*eps
assert s.cancel(m.diff(r) - 4*s.pi*r**2*eps/c**2) == 0
assert s.cancel(P.diff(r) + G*(eps+P)*(m+4*s.pi*r**3*P/c**2)/(c**2*r**2*(1-chi))) == 0
assert s.cancel(4*s.pi*r**3*P/(m*c**2)-w) == 0
assert s.cancel(-P.diff(r)/(eps+P)-2*w/((1+w)*r)) == 0
assert s.limit(r**3*P, r, 0, dir="+") == 0
newton_sq = (8*s.pi/G)*s.integrate(-r**4*P.diff(r), (r, 0, R))
assert s.cancel(newton_sq/m.subs(r, R)**2 - D) == 0
guard_sq = (1+s.Rational(13, 5)*w)**2
difference = D-guard_sq
assert s.expand(difference - 4*w*(5-36*w)/25) == 0
assert difference.subs(w, s.Rational(1, 10)) == s.Rational(14, 625)
assert difference.subs(w, s.Rational(5, 36)) == 0
assert difference.subs(w, s.Rational(1, 4)) < 0
assert s.limit(D, w, 0, dir="+") == 1
assert s.expand(1+16*w+3*w**2-D) == 10*w+2*w**2
print("PASS F05 SI singular TOV, horizon margin, lapse, mass integral, guard threshold and R202 comparison")
