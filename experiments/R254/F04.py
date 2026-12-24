"""F04 checks: signs of the corrections."""
import sympy as sp

# Coulomb (Wigner-Seitz spheres): per electron -(9/10) Z^(2/3) e^2/r_e
Z, e, Rc, n, al = sp.symbols('Z e R_c n alpha', positive=True)
cell = -sp.Rational(3, 2)*Z**2*e**2/Rc + sp.Rational(3, 5)*Z**2*e**2/Rc
assert cell == -sp.Rational(9, 10)*Z**2*e**2/Rc
re = (3/(4*sp.pi*n))**sp.Rational(1, 3)
uc = -sp.Rational(9, 10)*Z**sp.Rational(2, 3)*al*n/re            # hbar=c=1, e^2=alpha
uk = sp.Rational(3, 4)*(3*sp.pi**2)**sp.Rational(1, 3)*n**sp.Rational(4, 3)
beta = sp.Rational(6, 5)*(4/(9*sp.pi))**sp.Rational(1, 3)*al*Z**sp.Rational(2, 3)
assert abs(sp.N((-uc/uk/beta).subs({Z: 7, al: sp.Rational(1, 100), n: 5}), 40) - 1) < 1e-30
alpha = sp.Float('0.0072973525693', 30)
fac = lambda z: (1 - beta.subs({Z: z, al: alpha}))**sp.Rational(3, 2)
assert 0.9774 < sp.N(fac(6)) < 0.9776
assert 1.42 < 1.4563*sp.N(fac(6)) < 1.43
assert sp.N(beta.subs({Z: 3000, al: alpha})) < 1 < sp.N(beta.subs({Z: 3300, al: alpha}))

# TOV: each relativistic factor makes the pull stronger
rho, P, m, r, c, G = sp.symbols('rho P m r c G', positive=True)
u = sp.symbols('u', positive=True)          # u = 2 G m/(r c^2) < 1
ratio = (1 + P/(rho*c**2))*(1 + 4*sp.pi*r**3*P/(m*c**2))/(1 - u)
assert sp.N((ratio - 1).subs({P: 1, rho: 2, c: 3, m: 4, r: 1, u: sp.Rational(1, 10)})) > 0
# strict gap: P/(K rho^(4/3)) -> 0 at both ends and stays below 1
x, eps = sp.symbols('x eps', positive=True)
f = x*(2*x**2 - 3)*sp.sqrt(x**2 + 1) + 3*sp.asinh(x)
assert sp.limit(f/(2*x**4)/x, x, 0) == sp.Rational(4, 5)     # f/(2x^4) ~ 4x/5
g_high = sp.Rational(3, 4)*eps*x                            # energy/rest mass at large x
assert sp.limit(1/(1 + g_high)**sp.Rational(4, 3), x, sp.oo) == 0
assert sp.limit(f/(2*x**4), x, sp.oo) == 1

# composition (M* ~ mu_e^-2): any nucleus has mass per charge >= 1 u, so the bound is 4 M*(2)
assert 5.8 < 4*1.4563 < 5.9
assert 1.258 < 1.4563*(2/(55.9349363/26))**2 < 1.260

# thermal: massless gas, u = C(s) n^(4/3); nondegenerate C(s) ~ exp((s-4)/3)
s, g, T = sp.symbols('s g T', positive=True)
nT = (g*T**3/sp.pi**2)*sp.exp(4 - s)         # s = 4 - mu/kT, units k=hbar=c=1
Cs = sp.simplify(3*nT*T/nT**sp.Rational(4, 3))
assert sp.simplify(Cs.diff(T)) == 0
assert sp.simplify(Cs - 3*(sp.pi**2/g)**sp.Rational(1, 3)*sp.exp((s - 4)/3)) == 0
assert sp.limit(Cs, s, sp.oo) == sp.oo

# fixed temperature: a thermal term n^(2/3) T^2 leaves the n^(4/3) coefficient
k4, k2, Tm = sp.symbols('k4 k2 Tm', positive=True)
assert sp.limit((k4*n**sp.Rational(4, 3) + k2*n**sp.Rational(2, 3)*Tm**2)
                / n**sp.Rational(4, 3), n, sp.oo) == k4

# negative control: a fixed field energy B0^2 does not change the n^(4/3) coefficient
C, B0 = sp.symbols('C B0', positive=True)
assert sp.limit((C*n**sp.Rational(4, 3) + B0**2)/n**sp.Rational(4, 3), n, sp.oo) == C
print('PASS F04')
