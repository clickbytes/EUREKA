"""E-010. Exact TOV identities and the separate integrated lower bound."""
import sympy as s

G, c, r, m, P, e, W, M, R = s.symbols("G c r m P e W M R", positive=True)
pi = s.pi
w, chi, eta = P/e, 2*G*m/(r*c**2), 4*pi*r**3*P/(m*c**2)
dm = 4*pi*r**2*e/c**2
fall = G*(e+P)*(m+4*pi*r**3*P/c**2)/(c**2*r**2*(1-chi))
dD = 8*pi*r**4*fall/G
assert s.cancel(-1/(P*(1+1/w)) + 1/(e+P)) == 0
assert s.cancel((1-chi)*dD - (1+w)*(1+eta)*2*m*dm) == 0
assert s.cancel(chi*dD - 16*pi*m*r**3*fall/c**2) == 0
f = s.Function("P")(r)
for k in (3, 4):
    assert s.expand(-r**k*f.diff(r) - k*r**(k-1)*f + (r**k*f).diff(r)) == 0
area = W*M*c**2/(4*pi)  # bound on integral r² P dr
assert s.cancel(16*pi*M*3*area/c**2 - 12*W*M**2) == 0
assert s.cancel(8*pi*4*R*area/G - 8*W*M*R*c**2/G) == 0
assert s.expand((1+W)*(1+3*W)+12*W) == 1+16*W+3*W**2

# Uniform-density interior, G=c=1, length scaled so chi=r².
a = s.Rational(4, 5)
root = s.sqrt(1-r**2)
energy = 3/(8*pi)
mass = r**3/2
pressure = energy*(root-a)/(3*a-root)
cap = s.Rational(1, 7)
sub = {e: energy, P: pressure, G: 1, c: 1, m: mass}
assert s.simplify(fall.subs(sub)+pressure.diff(r)) == 0
assert dm.subs(sub) == mass.diff(r)
assert s.simplify((eta-3*w).subs(sub)) == 0
assert pressure.subs(r, 0) == energy*cap
for radius, ratio in [(s.Rational(7, 25), s.Rational(1, 9)), (s.Rational(3, 5), 0)]:
    assert pressure.subs(r, radius) == energy*ratio
    assert 0 < radius**2 < 1
    # Stronger pointwise bound for this solution implies the new integral one.
    assert (1+cap)*(1+3*cap)/(1-radius**2) <= 1+16*cap+3*cap**2
print("PASS F01 signed lapse, TOV elimination, pressure moments, W-only bound, regular interior and surface")
