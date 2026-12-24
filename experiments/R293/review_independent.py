"""Independent exact checks for the review of R293. Imports no author code and reads no register."""
import sympy as sp

x, p, s, a, th, w, g, t, z = sp.symbols('x p s a theta omega g t z', positive=True)
n0 = lambda u: 1 / (sp.exp(u) - 1)

# 1. Transport: n_o(w) = n_s(s w). Any f(w/T) keeps its form with T -> T/s.
f = sp.Function('f')
assert f(s * w / th) == f(w / (th / s))
# negative control: an argument w/T + w^2 is not of that form
h = lambda om, T: om / T + om**2
assert sp.simplify(h(s * w, th) - h(w, th / s)).subs({s: 2, w: 1, th: 1}) != 0

# 2. A quanta-conserving, frequency-changing map with isotropic statistics (breaks FRE only).
# N(x) ~ x^2 n. A fraction p moves from x to 2x.
new = (1 - p) * n0(x) + p * n0(x / 2) / 8
# number: int x^2 n0(x/2)/8 dx = int y^2 n0(y) dy with x = 2y (exact change of variables)
y = sp.symbols('y', positive=True)
assert sp.simplify((x**2 * n0(x / 2) / 8).subs(x, 2 * y) * 2 - y**2 * n0(y)) == 0
# low x fixes T' = 1 - 3p/4; high x then needs the tail exp(-x/T'), but the tail is exp(-x/2)
low = sp.limit(new * x, x, 0)
assert sp.simplify(low - (1 - sp.Rational(3, 4) * p)) == 0
assert sp.limit((new * sp.exp(x / 2)).subs(p, sp.Rational(1, 4)), x, sp.oo) == sp.Rational(1, 32)

# 3. A half-transparent screen at rest between source and observer: each quantum is either
# passed or sent elsewhere, so the number is kept; the image flux halves and D_L grows by sqrt(2).
L, dL, z = sp.symbols('L d_L z', positive=True)
flux = L / (4 * sp.pi * dL**2)
new_dL = sp.solve(sp.Eq(L / (4 * sp.pi * t**2), flux / 2), t)[0]
assert sp.simplify(new_dL / dL - sp.sqrt(2)) == 0

# 4. Uniform universe, moving observer: T depends on direction (COS alone is not enough).
b, mu = sp.symbols('beta mu_c')
T = lambda m: sp.sqrt(1 - b**2) / (1 - b * m)
assert sp.simplify((T(1) / T(-1)).subs(b, sp.Rational(1, 3))) == 2

# 5. Two places of last contact with different T_s/(1+z), each partly seen: not thermal.
u = sp.symbols('u', positive=True)
mix = (n0(u) + n0(u / 2)) / 2                      # temperatures 1 and 2
low = sp.limit(mix * u, u, 0)
assert low == sp.Rational(3, 2)
assert sp.limit(mix * sp.exp(u / 2), u, sp.oo) == sp.Rational(1, 2)   # tail of T=2, not of T=3/2

# 6. Massive-type dispersion: homogeneity of E(p) is NOT needed once mu' is free.
E0, mu0, beta, q = sp.symbols('E0 mu0 beta q', positive=True)
T1 = a**(-beta)
mu1 = E0 - a**(-beta) * (E0 - mu0)
lhs = E0 + (a**beta) * q**beta - mu0               # E(a q) - mu0, T0 = 1
rhs = (E0 + q**beta - mu1) / T1
assert sp.simplify(lhs - rhs) == 0
assert sp.simplify(sp.expand_log(sp.log(a * q) - (sp.log(q) + sp.log(a)), force=True)) == 0

# 7. SPC kept (one step lam), one-state-per-step broken with g(w) states: form lost.
lam = sp.symbols('lambda', positive=True)
qq = sp.exp(-lam * w / th)
G = 1 + w                                          # number of oscillator-like states per mode
mean = lambda om, temp: (1 + om) * lam / (sp.exp(lam * om / temp) - 1)
# Z = (1-q)^(-G): mean action = lam G q/(1-q)
Zlog = -sp.symbols('G') * sp.log(1 - sp.exp(-lam * x))
assert sp.simplify(-sp.diff(Zlog, x) - lam * sp.symbols('G') / (sp.exp(lam * x) - 1)) == 0
d = (mean(2 * w, th) - mean(w, th / 2)).subs({w: 1, th: 1, lam: 1})
assert d.evalf() != 0

# 8. Tired light: the straight rays are rays of the phase S = z - t (eikonal holds),
# but a momentum k0 exp(-g z) is the gradient of no static-frequency phase on the cone.
zz, k0 = sp.symbols('zz k0', positive=True)
S = zz - t
assert sp.diff(S, t)**2 - sp.diff(S, zz)**2 == 0
kz = k0 * sp.exp(-g * zz)
om = kz                                            # cone
# integrability of (k_z, -om) = dS: d_t k_z = -d_z om
assert sp.simplify(sp.diff(kz, t) + sp.diff(om, zz)) != 0

# 9. Massive particles: thermal in energy at a later time only for m = 0 (with a != 1).
p2, m, T0, Tn = sp.symbols('p2 m T0 Tn', positive=True)
e_old, e_new = sp.sqrt(a**2 * p2 + m**2) / T0, sp.sqrt(p2 + m**2) / Tn
diff = sp.diff(e_old - e_new, p2)
assert sp.simplify(diff.subs({m: 0, Tn: T0 / a})) == 0
assert sp.simplify(diff.subs({m: 1, Tn: T0 / a, a: 2, p2: 1, T0: 1})) != 0

# 10. Values quoted from abstracts.
R = sp.Rational
assert abs(R(513, 100) - R(2728, 1000) * R(189, 100)) < R(6, 100)
assert (R(513, 100) - R(2728, 1000)) / R(6, 100) > 40
# Second round (paper P182).
# 11. EGN with n = J/lambda0 and additive quantum energies gives E = J w. So a start with
# E = J w^(1+sigma) has quantum energy lambda0 w^(1+sigma): it does not keep EGN.
lam0, J, sig = sp.symbols('lambda0 J sigma', positive=True)
nq = J / lam0
assert sp.simplify(nq * (lam0 * w) - J * w) == 0
e_quantum = (J * w**(1 + sig)) / nq
assert sp.simplify(e_quantum - lam0 * w**(1 + sig)) == 0
assert sp.simplify((e_quantum - lam0 * w).subs({sig: 1, w: 2, lam0: 1})) != 0

# 12. Tired light with unchanged phase frequency: a wave spectrometer (frequency from the
# phase, power from the energy) reads n0/s at w. The s^3 formula needs frequency = E/lambda0.
states = lambda om: om**2
phase_read = states(w) * n0(w / th) * (lam0 * w / s) / (states(w) * lam0 * w)
assert sp.simplify(phase_read - n0(w / th) / s) == 0
number_nu = states(s * x) * n0(s * x / th) * s               # quanta per dnu at nu = x
assert sp.simplify(number_nu / states(x) - s**3 * n0(s * x / th)) == 0
assert sp.simplify((phase_read - s**3 * n0(s * w / th)).subs({s: 2, w: 1, th: 1})) != 0

# Third round.
# 13. Steps lambda0*(1+w): the mean action over lambda0 carries the factor (1+w); 1/(e^y - 1)
# alone counts steps of energy lambda0*(1+w)*w, which is not the energy law EGN.
ww, TT = sp.symbols('ww TT', positive=True)
step = 1 + ww
q3 = sp.exp(-step * ww / TT)
mean_over_unit = step * q3 / (1 - q3)
steps_count = q3 / (1 - q3)
assert sp.simplify(mean_over_unit / steps_count - step) == 0
assert sp.simplify((step * ww - ww).subs(ww, 1)) != 0

print('PASS review R293')
