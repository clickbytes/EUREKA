"""R277 F05: exact checks of the stable but unbounded examples."""
import sympy as sp

t = sp.symbols("t", real=True)
w1, w2, A, B, m, R = sp.symbols("w1 w2 A B m R", positive=True)

# Pais-Uhlenbeck: L = (qdd^2 - (w1^2+w2^2) qd^2 + w1^2 w2^2 q^2)/2
q = A * sp.cos(w1 * t) + B * sp.cos(w2 * t)
d = lambda k: sp.diff(q, t, k)
s, p = w1**2 + w2**2, w1**2 * w2**2
assert sp.simplify(d(4) + s * d(2) + p * q) == 0
# Ostrogradsky energy of this Lagrangian
En = (-s * d(1) - d(3)) * d(1) + d(2) * d(2) - (d(2)**2 - s * d(1)**2 + p * q**2) / 2
assert sp.simplify(sp.diff(En, t)) == 0
E0 = sp.factor(sp.simplify(En.subs(t, 0)))
assert sp.simplify(E0 - (w1**2 - w2**2) * (w1**2 * A**2 - w2**2 * B**2) / 2) == 0
assert E0.subs({w1: 2, w2: 1, A: 0, B: 1}) < 0 < E0.subs({w1: 2, w2: 1, A: 1, B: 0})

# Penning trap: w^2 - wc w + wz^2/2 = 0; circle energy m R^2 (w^2 - wz^2/2)/2
wp, wm = sp.symbols("wp wm", positive=True)
wc, wz2 = wp + wm, 2 * wp * wm
for a, other in ((wp, wm), (wm, wp)):
    assert sp.expand(a**2 - wc * a + wz2 / 2) == 0
    assert sp.expand(m * R**2 * (a**2 - wz2 / 2) / 2 - m * R**2 * a * (a - other) / 2) == 0
assert (wm * (wm - wp)).subs({wm: 1, wp: 5}) < 0 < (wp * (wp - wm)).subs({wm: 1, wp: 5})

# radiation reaction coefficients: fast mode damps, slow mode grows
gam = lambda a, b: a**3 / (a - b)
assert gam(5, 1) > 0 > gam(1, 5)
# evaluate formula (15) of Spohn at the quoted frequencies (SI, CODATA values)
e, c, me, eps = 1.602176634e-19, 299792458.0, 9.1093837015e-31, 8.8541878128e-12
tau = e**2 / (6 * 3.141592653589793 * eps * c**3 * me)
fc, fz = 164e9, 62e6
fm = fz**2 / (2 * fc)
Wp, Wm = 2 * 3.141592653589793 * (fc - fm), 2 * 3.141592653589793 * fm
tp, tm = (Wp - Wm) / (tau * Wp**3), (Wp - Wm) / (tau * Wm**3)
assert 0.074 < tp / 2 < 0.076    # energy decay time: the paper's 8e-2 s
assert 3e20 < tm < 5e20          # the paper quotes 3e14 s; not reproduced here
print("PASS R277 F05")
