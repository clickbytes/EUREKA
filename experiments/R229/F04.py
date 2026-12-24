"""F04: composition-dependent scales and dimensionless statistics."""
import sympy as sp
from common import zero

nuXo, nuYo, nuXe, nuYe, tau, Oo, Oe = sp.symbols('nXo nYo nXe nYe tau Oo Oe', positive=True)
opz = lambda no, ne: no / (ne * tau)
ratio = sp.simplify(opz(nuXo, nuXe) / opz(nuYo, nuYe))
assert zero(ratio - (nuXo / nuYo) / (nuXe / nuYe)) and tau not in ratio.free_symbols
# a change of description rescales every local frequency and the transfer factor
sub = {nuXo: Oo * nuXo, nuYo: Oo * nuYo, nuXe: Oe * nuXe, nuYe: Oe * nuYe}
assert zero(ratio.subs(sub, simultaneous=True) - ratio)

# power laws in x = m_e/m_p and y = v/Lambda
xo, xe, yo, ye, R_o, R_e = sp.symbols('xo xe yo ye Ro Re', positive=True)
ax, ay, bx, by = sp.symbols('KXx KXy KYx KYy', real=True)
nu = lambda R, x, y, p, q: R * x**p * y**q
rat = (opz(nu(R_o, xo, yo, ax, ay), nu(R_e, xe, ye, ax, ay)) / opz(nu(R_o, xo, yo, bx, by), nu(R_e, xe, ye, bx, by)))
S = sp.expand_log(sp.log(sp.powsimp(rat, force=True)), force=True)
assert zero(S - ((ax - bx) * (sp.log(xo) - sp.log(xe)) + (ay - by) * (sp.log(yo) - sp.log(ye))))

# blind direction of one pair, resolved by a third line
dx, dy = sp.symbols('dx dy')
p1 = (sp.Rational(1, 2), 0)
p2 = (1, sp.Rational(1, 3))
assert p1[0] * 1 + p1[1] * 0 != 0
blind = {dx: -p2[1], dy: p2[0]}
assert (p2[0] * dx + p2[1] * dy).subs(blind) == 0 and (p1[0] * dx + p1[1] * dy).subs(blind) != 0
assert sp.Matrix([p1, p2]).det() != 0

# two-scale model m = a*Lambda + b*v
a1, b1, a2, b2, Lam, v = sp.symbols('a1 b1 a2 b2 Lambda v', positive=True)
y = sp.symbols('y', positive=True)
lm1, lm2 = sp.log(a1 * Lam + b1 * y * Lam), sp.log(a2 * Lam + b2 * y * Lam)
f1, f2 = b1 * y / (a1 + b1 * y), b2 * y / (a2 + b2 * y)
assert zero(y * sp.diff(lm1 - lm2, y) - (f1 - f2))

# static redshift coefficient against free fall: beta - s = (A*/dA)(s* - s)
N = sp.symbols('N', positive=True)
A = sp.Function('A', positive=True)(N)
B = sp.Function('B', positive=True)(N)        # excited state rest energy A*
dl = lambda f: N * sp.diff(sp.log(f), N)
s_g, s_e, beta = dl(A), dl(B), dl(B - A)
assert zero((beta - s_g) - B / (B - A) * (s_e - s_g))
assert zero((beta - s_g).subs(B, 2 * A).doit())                       # equal fall
C = sp.symbols('C', positive=True)
assert not zero((beta - s_g).subs(B, A + C).doit())                   # control: unequal fall

# Newtonian form of the same result
m, mp, U, c, DE, b = sp.symbols('m m_p U c DeltaE beta')
Eg = m * c**2 - m * U
Ee = (m + DE / c**2) * c**2 - (m + (1 + b) * DE / c**2) * U
assert zero((Ee - Eg) - DE * (1 - (1 + b) * U / c**2))
print('PASS F04')
