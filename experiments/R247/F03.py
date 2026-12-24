"""R247/F03: exact checks of the oscillator bath."""
from sympy import (cos, diff, exp, integrate, oo, simplify, sin, sqrt, symbols)

t, s, x0, q0, p0 = symbols("t s x0 q0 p0", real=True)
m, w, c = symbols("m w c", positive=True)
# identity for an arbitrary (polynomial) path, both signs of t
path = x0 + 2 * t - 3 * t**2 + t**3 / 5


def driven(src, y0, v0):
    """Solve y'' + w^2 y = src (polynomial), y(0)=y0, y'(0)=v0."""
    part = sum((-1) ** n * diff(src, t, 2 * n) / w ** (2 * n + 2) for n in range(4))
    y = (part + (y0 - part.subs(t, 0)) * cos(w * t)
         + (v0 - diff(part, t).subs(t, 0)) * sin(w * t) / w)
    assert simplify(diff(y, t, 2) + w**2 * y - src) == 0
    assert simplify(y.subs(t, 0) - y0) == 0 and simplify(diff(y, t).subs(t, 0) - v0) == 0
    return y

q = driven(c * path / m, q0, p0 / m)
force = c * (q - c * path / (m * w**2))
# Mem(t) = int_0^t cos w(t-s) x'(s) ds obeys Mem''+w^2 Mem = x'', Mem(0)=0, Mem'(0)=x'(0)
mem = driven(diff(path, t, 2), 0, diff(path, t).subs(t, 0))
K = lambda u: c**2 / (m * w**2) * cos(w * u)
memory = c**2 / (m * w**2) * mem
xi = c * ((q0 - c * x0 / (m * w**2)) * cos(w * t) + p0 * sin(w * t) / (m * w))
assert simplify(force + memory - xi) == 0

# noise covariance with shifted variances kT_i/(m w^2) and momentum variance m kT_i
def cov(T, wi):
    return (c**2 * T / (m * wi**2)) * (cos(wi * t) * cos(wi * s) + sin(wi * t) * sin(wi * s))
w1, w2, T1, T2, T = symbols("w1 w2 T1 T2 T", positive=True)
Kt = lambda u, wi: c**2 / (m * wi**2) * cos(wi * u)
assert simplify(cov(T, w1) + cov(T, w2) - T * (Kt(t - s, w1) + Kt(t - s, w2))) == 0
bad = cov(T1, w1) + cov(T2, w2) - T1 * (Kt(t - s, w1) + Kt(t - s, w2))
assert simplify(bad) != 0 and simplify(bad.subs(T2, T1)) == 0
# unconditioned bath (q0 centred at 0) shifts the noise mean by -K(t) x0
assert simplify(xi.subs({q0: 0, p0: 0}) + K(t) * x0) == 0

# nonlinear coupling: force g'(x) c (q - c g/(m w^2)), with g = x^2
g = t**2 + 1
qg = driven(c * g / m, q0, p0 / m)
lhs = c * (qg - c * g / (m * w**2))
memg = driven(diff(g, t, 2), 0, diff(g, t).subs(t, 0))
rhs = c * ((q0 - c / (m * w**2)) * cos(w * t) + p0 * sin(w * t) / (m * w)) - c**2 / (m * w**2) * memg
assert simplify(lhs - rhs) == 0

# one-mode bath, free particle: a zero mode, so the velocity response does not decay
M, mm, W = symbols("M mm W", positive=True)
mu = M * mm / (M + mm)
chi_v = 1 / (M + mm) + mm / (M * (M + mm)) * cos(sqrt(mm * W**2 / mu) * t)
# check: unit kick on M gives v(0)=1/M and obeys M v' = K-memory equation
assert simplify(chi_v.subs(t, 0) - 1 / M) == 0
V = chi_v.subs({M: 2, mm: 3, W: 1})
# I(t) = int_0^t cos(t-s) V(s) ds satisfies I'' + I = V', I(0)=0, I'(0)=V(0); M V' + mm I = 0
I_ = -2 * diff(V, t) / 3
assert simplify(diff(I_, t, 2) + I_ - diff(V, t)) == 0
assert simplify(I_.subs(t, 0)) == 0 and simplify(diff(I_, t).subs(t, 0) - V.subs(t, 0)) == 0
assert simplify(2 * diff(V, t) + 3 * I_) == 0   # the free-particle memory equation

# Ohmic bath with cutoff L: K = g0 L exp(-L t), static friction g0
g0, L, z = symbols("g0 L z", positive=True)
assert integrate(g0 * L * exp(-L * t), (t, 0, oo)) == g0
# VACF transform (kT/M) M/(M z + Khat(z)) at z=0 gives D = kT/g0
Khat = g0 * L / (z + L)
assert simplify((T / (M * z + Khat)).subs(z, 0) - T / g0) == 0
print("PASS F03")
