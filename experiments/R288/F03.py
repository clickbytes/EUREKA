"""F03 exact countermodels."""
import sympy as sp

k, a, mu, al, lam = sp.symbols('k a mu alpha lambda', positive=True)
th, d_ = sp.symbols('theta delta', real=True)

# BAL / NRM: swallowed s wave
S0 = 0
f = (S0 - 1) / (2 * sp.I * k)
sc = 4 * sp.pi * sp.Abs(f)**2
ab = sp.pi / k**2 * (1 - abs(S0)**2)
fw = 4 * sp.pi / k * sp.im(f)
assert sp.simplify(sc + ab - fw) == 0 and sp.simplify(fw - 2 * sc) == 0

# NIW: converging solution of an elastic s-wave target
S = sp.cos(2 * d_) + sp.I * sp.sin(2 * d_)
Sc = S.subs(sp.I, -sp.I)
g = (1 - Sc) / (2 * sp.I * k)
out, inc = 1 / (2 * sp.I * k), -1 / (2 * sp.I * k) + g     # e^{ikr}/r and e^{-ikr}/r parts
assert sp.simplify(out - S * (-inc)) == 0                   # same target condition
sc = 4 * sp.pi * sp.expand(g * g.subs(sp.I, -sp.I))
fw = 4 * sp.pi / k * sp.im(sp.expand(g))
assert sp.trigsimp(sc + fw) == 0 and sp.trigsimp(sc - fw).subs(d_, 1) != 0

# PLW: two coherent beams on an s wave target, per unit incident intensity
phi = sp.symbols('phi', real=True)
power = sp.expand((1 + sp.exp(sp.I * phi)) * (1 + sp.exp(-sp.I * phi)))
assert power.subs(phi, 0) / 2 == 2                          # coherent: 2 sigma_1
assert sp.integrate(power, (phi, 0, 2 * sp.pi)) / (2 * sp.pi) / 2 == 1   # incoherent: sigma_1

# SRF: screened Coulomb, first Born order
t = sp.symbols('t', positive=True)                         # t = q^2
I = sp.integrate((2 * mu * al)**2 / (t + 1 / a**2)**2, (t, 0, 4 * k**2))
sig = sp.simplify(2 * sp.pi * I / (2 * k**2))              # dOmega = 2 pi dt/(2 k^2)
assert sp.simplify(sig - 16 * sp.pi * mu**2 * al**2 * a**4 / (1 + 4 * k**2 * a**2)) == 0
assert sp.limit(sig, a, sp.oo) == sp.oo

# dimension one: delta barrier; 3d formula fails
fp = -sp.I * lam / (k + sp.I * lam)
fm = fp
sig = sp.simplify(fp * fp.subs(sp.I, -sp.I) + fm * fm.subs(sp.I, -sp.I))
assert sp.simplify(sig + 2 * sp.re(sp.together(fp))) == 0
assert sp.simplify(sig - 2 * lam**2 / (k**2 + lam**2)) == 0
assert sp.simplify(4 * sp.pi / k * sp.im(sp.together(fp))).subs({k: 1, lam: 1}) < 0

# dimension two: partial waves
a_ = sp.symbols('a0:3', real=True)
b_ = sp.symbols('b0:3', real=True)
ms = [-1, 0, 1]
Sm = {m: a_[i] + sp.I * b_[i] for i, m in enumerate(ms)}
f0 = sp.sqrt(2 / (sp.pi * k)) * sp.exp(-sp.I * sp.pi / 4) * sum((Sm[m] - 1) / 2 for m in ms)
sc = (2 / (sp.pi * k)) * 2 * sp.pi * sum(((a_[i] - 1)**2 + b_[i]**2) / 4 for i in range(3))
ab = sum(1 - a_[i]**2 - b_[i]**2 for i in range(3)) / k
rhs = -2 * sp.sqrt(2 * sp.pi / k) * sp.re(sp.expand_complex(sp.exp(sp.I * sp.pi / 4) * f0))
assert sp.simplify(sc + ab - rhs) == 0

# general d: solid-angle stationary-phase coefficient
for d in (2, 3, 4, 5, 6):
    area = 2 * sp.pi**sp.Rational(d - 1, 2) / sp.gamma(sp.Rational(d - 1, 2))
    m = sp.Rational(d - 1, 2)
    gauss = sp.Rational(1, 2) * sp.gamma(m) * (2 * sp.I / k)**m       # int theta^(d-2) e^{ik theta^2/2}
    assert sp.simplify(area * gauss / (2 * sp.pi * sp.I / k)**m - 1) == 0
print('F03 PASS')
