"""F05: each countermodel breaks its target."""
import sympy as sp
from common import ricci, zero

Om, k, alpha, mu_e, mu_p, mu_P, Luv, b0, a0 = sp.symbols('Omega kappa alpha mu_e mu_p mu_P Lambda_UV b a0inv', positive=True)

G = lambda mi, mP: mi**2 / (8 * sp.pi * mP**2)     # G m^2/(hbar c)
assert zero(G(Om * mu_e, Om * mu_P) - G(mu_e, mu_P))
assert zero(G(Om * mu_e, mu_P) / G(mu_e, mu_P) - Om**2)                # E3 removed

assert not zero(((Om**(1 + k) * mu_e) / (Om * mu_p) - mu_e / mu_p).subs({k: 1, Om: 2}))  # E1
assert not zero((alpha * Om**k - alpha).subs({k: 1, Om: 2}))           # E2
# E5: one-loop inverse coupling, cutoff fixed against cutoff scaled
inv = lambda cut, mass: a0 + b0 * sp.log(cut / mass)
assert zero(sp.expand_log(inv(Om * Luv, Om * mu_e) - inv(Luv, mu_e), force=True))
assert zero(sp.expand_log(inv(Luv, Om * mu_e) - inv(Luv, mu_e), force=True) + b0 * sp.log(Om))

# massive photon, mass scaled with Omega: same in both descriptions, not the z formula
ko, mg, ae, ao = sp.symbols('kbar m a_e a_o', positive=True)
w = lambda a: sp.sqrt(ko**2 + (a * mg)**2) / a                          # per local atom
assert not zero((w(ae) / w(ao) - ao / ae).subs({ko: 1, mg: 1, ae: 1, ao: 2}))
assert zero((w(ae) / w(ao) - ao / ae).subs(mg, 0))

# opacity
tau, S, L, s = sp.symbols('tau S L s', positive=True)
F = L * sp.exp(-tau) / (4 * sp.pi * S**2 * s**2)
assert zero(sp.sqrt(L / (4 * sp.pi * F)) / (S / s) - s**2 * sp.exp(tau / 2))
# E3b: Lambda not scaled
Lam = sp.symbols('Lambda', positive=True)
assert zero((Om**2 * Lam) / (Om * mu_P)**2 - Lam / mu_P**2)
assert zero((Lam / (Om * mu_P)**2) / (Lam / mu_P**2) - Om**-2)

# E11: curvature coupling in description E shifts the vacuum value with R(t)
t, hh, v, lam, xi, R = sp.symbols('t hh v lambda xi R', positive=True)
pot = lam * (hh - v**2 / 2)**2 + xi * R * hh            # hh = |H|^2
h_min = sp.solve(sp.diff(pot, hh), hh)[0]
assert zero(h_min - (v**2 / 2 - xi * R / (2 * lam)))
R_matter = 4 / (3 * t**2)                               # a = t^(2/3), units c = 1
assert not zero(sp.diff(h_min.subs(R, R_matter), t))

# E12: moving source. E13: evolving intrinsic duration
bet, ae2, ao2, tau0 = sp.symbols('beta_v a_e a_o tau0', positive=True)
doppler = sp.sqrt((1 + bet) / (1 - bet))
assert not zero((ao2 / ae2 * doppler - ao2 / ae2).subs({bet: sp.Rational(3, 5), ae2: 1, ao2: 2}))
s_ = sp.symbols('s', positive=True)                      # 1+z
assert not zero((s_ * (tau0 / s_) / tau0 - s_).subs(s_, 2))

# E7: vacuum Kasner solves Einstein's equations and has two redshift laws
T_, x1, x2, x3 = Y = sp.symbols('T x1 x2 x3', positive=True)
p = (sp.Rational(-1, 3), sp.Rational(2, 3), sp.Rational(2, 3))
g = sp.diag(-1, *[T_**(2 * q) for q in p])
_, Ric = ricci(g, Y)
assert Ric == sp.zeros(4)
# comoving observers, conserved covariant k_i: omega = |k_i| / a_i along axis i
om = lambda i, at: at**(-p[i])
assert zero(om(0, 1) / om(0, 8) - sp.Rational(1, 2)) and zero(om(1, 1) / om(1, 8) - 4)
print('PASS F05')
