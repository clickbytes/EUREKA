"""Independent exact checks for the R255 review. Imports no author code and reads no files."""
import itertools

import sympy as sp
from mpmath import mp, mpf, log, cosh, tanh, atanh, findroot, diff, sqrt, exp

mp.dps = 40
R = sp.Rational
s, x, m, w = sp.symbols("s x m w", positive=True)

# F01: Landau exponents, t = -s, f = -a s m^2 + b m^4
a, b, h = sp.symbols("a b h", positive=True)
f = -a*s*m**2 + b*m**4
m0 = sp.sqrt(a*s/(2*b))
assert sp.simplify(sp.diff(f, m).subs(m, m0)) == 0
assert sp.simplify(sp.diff(f, m, 2).subs(m, m0) - 4*a*s) == 0
assert sp.simplify(sp.diff(f.subs(m, m0), s, 2) + a**2/(2*b)) == 0
# cubic term at a = 0: first-order jump before a reaches zero
aa, c = sp.symbols("aa c", positive=True)
F = aa*m**2/2 - c*m**3/3 + b*m**4/4
at = 2*c**2/(9*b)
ms = 2*c/(3*b)
assert sp.simplify(F.subs({aa: at, m: ms})) == 0
assert sp.simplify(sp.diff(F, m).subs({aa: at, m: ms})) == 0

# F01 finding: the |m|^(7/2) model also breaks the quartic premise
assert sp.limit((m**R(7, 2) + m**4)/m**4, m, 0) == sp.oo
# replacement that breaks only C^4: f = -s u + u^4/(u^2+s^(3/2)), u = m^2
u = sp.Symbol("u", positive=True)
g = -s*u + u**4/(u**2 + s**R(3, 2))
assert sp.limit(g.subs(s, 0)/u**2, u, 0) == 1                    # f(0,m) = m^4
assert sp.limit(g.subs(s, w)/u, u, 0) == -w                      # f_mm(t,0) = 2t
scaled = sp.cancel(g.subs({s: w**12, u: x*w**10})/w**22)
assert sp.limit(scaled, w, 0) == -x + x**4                       # u ~ s^(5/6), beta = 5/12
x0 = R(1, 4)**R(1, 3)
assert sp.simplify(sp.diff(-x + x**4, x).subs(x, x0)) == 0
assert sp.simplify(4*x0*sp.diff(-x + x**4, x, 2).subs(x, x0)) == 12   # f_mm = 12 s, gamma = 1
assert 2 - R(22, 12) == R(1, 6) and R(5, 12) != R(1, 2)

# F01 finding: under C^4 an odd remainder m|m|^(7/2) gives depth difference s^(9/4), not s^(5/2)
mz = sp.sqrt(s/2)
depth = 2*mz**R(9, 2)
assert sp.limit(depth/s**R(9, 4), s, 0) > 0
assert sp.limit(depth/s**R(5, 2), s, 0) == sp.oo
assert sp.limit((depth/(2*mz))/s**2, s, 0) == sp.oo              # h* is not O(t^2)

# F02: relations from homogeneity, derived from F(lambda^p t, lambda^q h) = lambda F
p, q = sp.symbols("p q", positive=True)
al, be, ga, de = 2 - 1/p, (1 - q)/p, (2*q - 1)/p, q/(1 - q)
assert sp.simplify(al + 2*be + ga - 2) == 0 and sp.simplify(ga - be*(de - 1)) == 0

# F02 finding: the FDT countermodel has a divergent space integral of G
qq, r = sp.symbols("qq r", positive=True)
assert sp.limit(1/(qq*(r + qq**2)), qq, 0) == sp.oo              # integral of G = G(q->0)
G2 = 1/(r + qq**2)**2                                            # replacement
assert G2.subs(qq, 0) == r**-2                                   # finite integral
assert R(1, 2)*(2 - (-2)) == 2 != 1                              # nu(2-eta) against gamma = 1

# F02/F03 finding: spherical model below Tc, D = 3: dh/dm = 0 at spontaneous m
h3 = m*(m**2 - s)**2
assert sp.diff(h3, m).subs(m, sp.sqrt(s)).expand() == 0          # chi' infinite
h5 = m*(m**2 - s)                                                # D > 4
assert sp.simplify(sp.diff(h5, m).subs(m, sp.sqrt(s)) - 2*s) == 0

# F02: the author's NZA example, joint concavity in (t,h) (not checked by the author)
t, H = sp.symbols("t H", positive=True)
P = (t**6 + H**4)**R(1, 3)
S = t**6 + H**4
ptt = sp.simplify(sp.diff(P, t, 2)*S**R(5, 3))
assert sp.simplify(ptt - (2*t**10 + 10*t**4*H**4)) == 0
assert sp.factor(sp.together(sp.diff(P, H, 2) - 4*H**2*(H**4 + 9*t**6)/(9*S**R(5, 3)))) == 0
det = sp.hessian(P, (t, H)).det()
assert sp.simplify(det - 8*H**2*t**4*(5*H**4 + 9*t**6)/(9*S**R(7, 3))) == 0   # g = -P is jointly concave

# F04 finding: equal zero-field free energy does not give equal gamma (bipartite F against AF)
K, hh = sp.symbols("K h")


def Z(Jsign):
    tot = 0
    for cfg in itertools.product((1, -1), repeat=4):
        bond = sum(cfg[i]*cfg[(i + 1) % 4] for i in range(4))
        tot += sp.exp(Jsign*K*bond + hh*sum(cfg))
    return tot


assert sp.simplify(Z(1).subs(hh, 0) - Z(-1).subs(hh, 0)) == 0
chi = lambda z: sp.diff(sp.log(z), hh, 2).subs(hh, 0)
assert abs(sp.N((chi(Z(1)) - chi(Z(-1))).subs(K, 1))) > 1
# same singular f(t,0), different delta
g1 = lambda tt, hv: -(tt**6 + hv**4)**R(1, 2)
g2 = lambda tt, hv: -(tt**9 + hv**4)**R(1, 3)
assert g1(t, 0) == g2(t, 0) == -t**3
assert g1(0, H) == -H**2 and g2(0, H) == -H**R(4, 3)

# F03: spherical integral and exponents
for D in (R(5, 2), R(3), R(7, 2)):
    val = sp.Integral(x**(D - 3)/(1 + x**2), (x, 0, sp.oo)).evalf(20)
    assert abs(val - (sp.pi/(2*sp.sin(sp.pi*(D - 2)/2))).evalf(20)) < 1e-8
D = sp.Symbol("D")
kap = 2/(D - 2)                                                  # r ~ (t+m^2)^kap
sal, sbe, sga, sde, snu = (D - 4)/(D - 2), R(1, 2), kap, 1 + 2*kap, kap/2
for e in (sal + 2*sbe + sga - 2, sga - sbe*(sde - 1), sga - 2*snu, 2 - sal - D*snu):
    assert sp.simplify(e) == 0
mu = sp.Symbol("mu", positive=True)
assert sp.simplify((2 - sp.pi/mu) + sp.pi/(8*mu) + 7*sp.pi/(8*mu) - 2) == 0

# F04: decimations by direct spin sums
R2 = lambda k: log((exp(4*k) + 2 + exp(-4*k))/4)/2               # ((2cosh2K)/2)^2
assert abs(R2(mpf("0.7")) - log(cosh(mpf("1.4")))) < mpf("1e-35")
Ks = findroot(lambda k: R2(k) - k, mpf("0.6"))
lam = diff(R2, Ks)
alpha_D = 2 - log(4)/log(lam)
assert mpf("-0.68") < alpha_D < mpf("-0.67")
R3 = lambda k: 3*atanh(tanh(k)**3)
K3 = findroot(lambda k: R3(k) - k, mpf("1.1"))
assert log(lam)/log(2) - log(diff(R3, K3))/log(3) > mpf("0.008")
# TSV model: alpha becomes 2 alpha - 2, and both sides are disordered (K' < K*)
sg = findroot(lambda z: -z*atanh(z) - log(1 - z*z)/2 + Ks, (mpf("0.5"), mpf("0.999999")), solver="anderson")
KX = lambda bb: -2*sg*bb + log(cosh(2*bb))
b0 = atanh(sg)/2
for e in (mpf("1e-3"), -mpf("1e-3")):
    assert R2(KX(b0 + e)) < Ks
alpha_X = 2 - 2*(2 - alpha_D)
assert abs(alpha_X - (2*alpha_D - 2)) < mpf("1e-30") and abs(alpha_X - 2*alpha_D) > 1

# F05: Potts decimation by spin sum, long range, helium
for n in (2, 3):
    xv = R(7, 3)
    same = sum(xv**(2 if k == 0 else 0) for k in range(n))       # both ends equal
    other = sum(xv**((k == 0) + (k == 1)) for k in range(n))
    assert same == xv**2 + n - 1 and other == 2*xv + n - 2
pm = ((x**2 + 2)/(2*x + 1))**2
assert pm.subs(x, 4) == 4 and sp.diff(pm, x).subs(x, 4) == R(16, 9)
sig = sp.Symbol("sig", positive=True)
k2 = sig/(D - sig)
lal, lga, lde, lnu = (D - 2*sig)/(D - sig), k2, 1 + 2*k2, k2/sig
for e in (lal + 1 + lga - 2, lga - (lde - 1)/2, lga - lnu*sig, 2 - lal - D*lnu):
    assert sp.simplify(e) == 0
nu = 1/(3 - mpf("1.51136"))
al_b = 2 - 3*nu
assert abs(al_b + mpf("0.01526")) < mpf("1e-5")
assert 5.8 < (mpf("-0.0127") - al_b)/sqrt(2)/mpf("0.0003") < 6.3

# ---- second round (2026-12-24) ----
tau, hf, tv = sp.symbols("tau h t", positive=True)
# CVX countermodel meets the three one-sided bounds; C_H -> 0 from below at h>0
gc = -hf*tau**R(1, 4) - hf**2/(2*tau)                          # tau = -t
assert sp.limit(-sp.diff(gc, hf), hf, 0) == tau**R(1, 4)
assert -sp.diff(gc, hf, 2) == 1/tau
assert sp.limit(sp.diff(gc, tau, 2)/hf, hf, 0) == R(3, 16)*tau**R(-7, 4)    # C_H = -T g_tt < 0
assert sp.limit(-sp.diff(gc, tau, 2), hf, 0) == 0
# linear flows: recursion, and the TSV example at the author's script values is analytic
for y in (R(3, 4), R(3, 2)):
    assert (3*2/y) % 2 == 0                                     # |t^3|^(D/y) is an even power
assert (3*2/R(7, 5)).q != 1                                     # y = 7/5 gives a real singularity
# NDI flow with field: m -> b^(3/2) m, D = 5 gives y_h = 7/2, y_v = -1, y_w = -4
assert (5 - R(3, 2), 5 - 4*R(3, 2), 5 - 6*R(3, 2)) == (R(7, 2), -1, -4)
# flow route: a transverse but mixed field u_h = h + t changes beta along h = 0 (1/3, not 1/2)
z = sp.Symbol("z", positive=True)                               # t = z^3
scaled_eq = sp.expand((2*z**3*(z*x) + 4*(z*x)**3 - z**3)/z**3)
assert scaled_eq.subs(z, 0) == 4*x**3 - 1
assert sp.Matrix([[1, 0], [1, 1]]).det() != 0                   # (t,h) -> (u_t,u_h) is transverse

print("alpha diamond", mp.nstr(alpha_D, 5), "alpha tuned", mp.nstr(alpha_X, 5))
print("PASS R255 review")
