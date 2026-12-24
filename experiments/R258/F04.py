"""Exact checks for F04."""
import sympy as sp
from common import x, w, zero, defects, parts, hilbert

I = sp.I
t = sp.symbols("t", positive=True)

# probe (2t-1)e^{-t}
s = sp.symbols("s", positive=True)
F = (1 + I * x) / (1 - I * x) ** 2
assert zero(sp.laplace_transform((2 * t - 1) * sp.exp(-t), t, s, noconds=True) - F.subs(x, I * s))
assert F.subs(x, I) == 0
Q = F / (1 - I * x)                                   # chi0 F
Om = 1
P = (Q.subs(x, x + Om) + Q.subs(x, x - Om)) / 2
assert sp.simplify(P.subs(x, I)) == -sp.Rational(11, 125)
# control: a probe without a zero leaves X finite at i
F1 = 1 / (1 - I * x)
assert F1.subs(x, I) != 0
# every harmonic obeys the relations
assert all(zero(d) for d in defects(1 / (1 - I * x) / 2))

# parametric power, w=1
ph, b, cr, ci, tt = sp.symbols("ph b cr ci tt", real=True)
chi = cr + I * ci
f = sp.cos(tt + ph)
p = (1 + b * sp.cos(2 * tt)) * sp.re(sp.expand_complex(chi * sp.exp(-I * ph) * sp.exp(-I * tt)))
mean = sp.integrate(sp.expand(sp.expand_trig(f * sp.diff(p, tt)).rewrite(sp.exp)), (tt, 0, 2 * sp.pi)) / (2 * sp.pi)
claim = (ci + b / 2 * sp.im(sp.expand_complex(sp.conjugate(chi) * sp.exp(2 * I * ph)))) / 2
assert sp.simplify(sp.expand((mean - claim).rewrite(sp.cos))) == 0

# cubic nonlinearity
th = sp.symbols("th", real=True)
assert zero(sp.integrate(sp.cos(th) ** 4, (th, 0, 2 * sp.pi)) / sp.pi - sp.Rational(3, 4))
H = 1 / (1 - I * x)
D = sp.cancel(H * H * sp.conjugate(H))
assert zero(D - 1 / ((1 - I * x) ** 2 * (1 + I * x))) and sp.denom(D).subs(x, I) == 0
assert not zero(defects(D)[0])

# unstable oscillator (G=-6, poles +-4 + 3i): real-axis formula obeys the anticausal relations
bad = 1 / (25 - x**2 + 6 * I * x)
re_, im_ = parts(bad)
assert zero(re_.subs(x, w) + hilbert(im_))
assert not zero(re_.subs(x, w) - hilbert(im_))
# shifted line Im w = 4 > 3: relations hold there
assert all(zero(d) for d in defects(sp.cancel(1 / (25 - (x + 4 * I) ** 2 + 6 * I * (x + 4 * I)))))

# inverse permittivity
inv = 1 - 3 / (1 - x**2 - I * x)
eps = sp.cancel(1 / inv)
assert zero(eps - (x**2 + I * x - 1) / ((x - I) * (x + 2 * I)))
assert eps.subs(x, 0) == -sp.Rational(1, 2)
z = sp.symbols("z")
assert all(sp.im(r) < 0 for r in sp.solve(z**2 + I * z - 1))      # 1/eps: poles below the axis, causal
assert not zero(defects(eps - 1)[0])
assert zero(sp.im(sp.cancel(-inv).subs(x, 2)) - sp.im(3 / (1 - 4 - 2 * I))) and sp.im(3 / (1 - 4 - 2 * I)) > 0
print("F04 ok")
