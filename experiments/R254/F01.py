"""F01 checks: the transport inequality, the massive gas, the many-body bounds."""
from fractions import Fraction as F
import sympy as sp

s, t, x = sp.symbols('s t x', positive=True)

# (1) Key pointwise inequality: (4-t) <= 3 t^(-1/3), t = s^3.
poly = s**4 - 4*s + 3
assert sp.expand(poly - (s - 1)**2*(s**2 + 2*s + 3)) == 0
assert sp.discriminant(s**2 + 2*s + 3, s) < 0
# negative control: with any smaller constant it fails at s=1
assert (s**4 - 4*s + F(29, 10)).subs(s, 1) < 0
# negative control: the same step fails for a gas with P ~ rho^(5/3) (kinetic t^(-2/3))
assert (3*t**sp.Rational(-2, 3) - (4 - t)).subs(t, sp.Rational(8, 5)) < 0

# (2) Integration by parts: 3 phi + r phi' = (4 l2 - l1)/l2^2 with phi = r/T(r).
r = sp.symbols('r', positive=True)
T = sp.Function('T')(r)
phi = r/T
l1, l2 = T.diff(r), T/r
assert sp.simplify(3*phi + r*phi.diff(r) - (4*l2 - l1)/l2**2) == 0
assert sp.simplify((phi*r**3).diff(r) - r**2*(3*phi + r*phi.diff(r))) == 0

# (3) Massive cold gas: P = A f(x) with f <= 2 x^4; kinetic energy t(p) >= pc - mc^2.
f = x*(2*x**2 - 3)*sp.sqrt(x**2 + 1) + 3*sp.asinh(x)
assert sp.simplify(f.diff(x) - 8*x**4/sp.sqrt(1 + x**2)) == 0
assert f.subs(x, 0) == 0            # so f(x) <= int 8 s^3 ds = 2 x^4
assert sp.expand((x**2 + 1) - x**2) > 0     # sqrt(x^2+1) - 1 >= x - 1

# (4) Kato bound: H >= (hbar c - (pi/4)(N-1) G m^2) sum|k| : threshold N-1 = 4/(pi a)
a, N = sp.symbols('a N', positive=True)       # a = G m^2/(hbar c)
pairs = N*(N - 1)/2
assert sp.simplify(pairs*2/N - (N - 1)) == 0  # each particle sits in N-1 pairs
thr = sp.solve(1 - sp.pi/4*(N - 1)*a, N)[0]
assert sp.simplify(thr - 1 - 4/(sp.pi*a)) == 0

# (5) Collapse bounds in a cube of side L (all distances <= sqrt(3) L).
M = sp.symbols('M', integer=True, positive=True)
Nf = 2*M**3
kin_f = sp.sqrt(3)*sp.pi*M*Nf                       # times hbar c / L
assert sp.simplify(kin_f - sp.sqrt(3)*sp.pi*2**sp.Rational(-1, 3)*Nf**sp.Rational(4, 3)) == 0
kin_b = sp.sqrt(3)*sp.pi*N
pot = a*N*(N - 1)/(2*sp.sqrt(3))
assert sp.simplify(sp.solve(sp.Eq(kin_b, pot), N)[0] - 1 - 6*sp.pi/a) == 0
assert sp.limit((N - 1)/N**sp.Rational(1, 3), N, sp.oo) == sp.oo

# (6) Lane-Emden n=3 balance: M = 4 pi (K/(pi G))^(3/2) w, no central density.
G, rc, K = sp.symbols('G rho_c K', positive=True)
a_len = sp.sqrt(K*rc**sp.Rational(-2, 3)/(sp.pi*G))
mass = sp.powsimp(4*sp.pi*a_len**3*rc, force=True)
assert sp.simplify(mass.diff(rc)) == 0
print('PASS F01')
