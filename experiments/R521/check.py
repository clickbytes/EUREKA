"""R521 exact vector identities and conditional upper-scale arithmetic; no simulation."""
from fractions import Fraction as F
import sympy as s

# S1: source and test-body charges in M-normalized canonical coordinates.
n = 3
h = s.Matrix(s.symbols('h0:3', real=True))
g = s.Matrix(s.symbols('g0:3', real=True))
fa, fb, da, db = s.symbols('f_a f_b d_a d_b', real=True)
Ha = (h + fa*g).dot(g)
Hb = (h + fb*g).dot(g)
eta_a = 2*da*Ha
eta_b = 2*db*Hb
Xa, Xb = eta_a/(2*da), eta_b/(2*db)
assert s.simplify(Xa - Xb - (fa-fb)*g.dot(g)) == 0
# Signed unequal test responses cancel after their own normalization.
assert s.simplify(eta_a/(2*da) - eta_b/(2*db) - (fa-fb)*g.dot(g)) == 0
# Zero source-composition difference has zero leverage.
assert s.simplify((fa-fb)*g.dot(g)).subs(fb, fa) == 0
# A single source can be hidden by choosing h=-f*g (counterexample).
assert s.simplify((-fa*g + fa*g).dot(g)) == 0
print('PASS S1-S2 signed normalization, common-vector cancellation, zero branches')

# S3: Gram determinant (Cauchy-Schwarz), equality and a transverse witness.
v = s.Matrix(s.symbols('v0:3', real=True))
gram = s.expand(g.dot(g)*v.dot(v) - g.dot(v)**2)
assert s.simplify(gram - sum((g[i]*v[j]-g[j]*v[i])**2 for i in range(3) for j in range(i+1, 3))) == 0
geq = s.Matrix([3, 4, 0])
veq = s.Matrix([6, 8, 0])
vperp = s.Matrix([-4, 3, 0])
assert geq.dot(veq)**2 == geq.dot(geq)*veq.dot(veq)
assert geq.dot(vperp) == 0 and vperp.dot(vperp) > 0
assert s.zeros(3, 1).dot(v) == 0
print('PASS S3 kinetic bound, equality and transverse zero-rate witness')

# S4: the field-normalization conversion used in R474/R478.
q, beta = s.symbols('q beta', real=True)
assert s.simplify(beta - q/s.sqrt(2)).subs(q, s.sqrt(2)*beta) == 0
print('PASS S4 beta=q/sqrt(2) convention')

# S5: exact rectangular absolute-cap envelope; distinct epochs are not combined statistically.
N2 = F(25, 10**13)       # 2.5e-12
D_E = F(283, 100000)     # +0.00283
D_S = F(5241, 10**6)     # |R517 Be-minus-Al| = 0.005241
F_DIFF = F(28, 1000)     # 0.081 - 0.053
ETA_E = N2 * D_E
ETA_S = F(21, 10**14)   # 2.1e-13
L_E = ETA_E/(2*D_E)
L_S = ETA_S/(2*D_S)
g2_max = (L_E + L_S)/F_DIFF
assert L_E == F(125, 10**14)
assert s.simplify(F_DIFF*g2_max - (L_E+L_S)) == 0
# Sharpness: choose normalized source responses at opposite box edges.
assert s.simplify((L_E - (-L_S)) - F_DIFF*g2_max) == 0
H0 = 67.4/(977.8e9)
OM, share = 0.315, 0.0085
rate = H0*(6*OM*share*float(g2_max))**0.5
for c in (0.0, 2/7):
    beta2 = 2.5e-12/(2*(c+0.081))
    rate_aligned = H0*(6*OM*share*beta2)**0.5
    print('aligned c, beta_max, illustrative rate', c, beta2**0.5, rate_aligned)
print('X_E, X_S, g2_max, g_max, q=sqrt(2)g, rate',
      float(L_E), float(L_S), float(g2_max), float(g2_max)**0.5,
      (2*float(g2_max))**0.5, rate)
assert abs(float(g2_max)**0.5 - 2.7571e-5) < 1e-9
assert abs(rate - 2.4088e-16) < 1e-20
print('PASS S5 conditional envelope arithmetic')
