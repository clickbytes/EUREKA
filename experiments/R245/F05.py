"""F05: growing-mass frame, averaging, experiment arithmetic."""
import sympy as sp
from common import zero, nonzero

eta, G, m0, c0 = sp.symbols("eta G m0 M0", positive=True)
a = sp.Function("a")(eta)
# Static frame: m = m0 a, Planck mass = M0 a, atomic time dt = (m/m0) d eta.
m, MP = m0 * a, c0 * a
H_atomic = (m.diff(eta) / m) / (m / m0)
Hexp = (a.diff(eta) / a) / a            # H = adot/a with dt = a d eta
zero(H_atomic - Hexp)
rho = sp.symbols("rho")                  # density in atomic units
H2 = sp.symbols("H2")
law_exp = H2 / m0**2 - (8 * sp.pi / 3) * (rho / m0**4) * (m0 / c0)**2
law_static = H2 / m0**2 - (8 * sp.pi / 3) * (rho * a**4 / m**4) * (m / MP)**2
zero(law_exp - law_static)
nonzero(law_exp - (H2 / m0**2 - (8 * sp.pi / 3) * (rho * a**4 / m**4) * (m / c0)**2))

# Averaging two regions.
t = sp.symbols("t")
V1, V2 = sp.Function("V1")(t), sp.Function("V2")(t)
V = V1 + V2
aD = V**sp.Rational(1, 3)
H1, H2_ = V1.diff(t) / (3 * V1), V2.diff(t) / (3 * V2)
a1, a2 = V1**sp.Rational(1, 3), V2**sp.Rational(1, 3)
f1, f2 = V1 / V, V2 / V
zero(aD.diff(t, 2) / aD - f1 * a1.diff(t, 2) / a1 - f2 * a2.diff(t, 2) / a2 - 2 * f1 * f2 * (H1 - H2_)**2)
zero((aD.diff(t) / aD)**2 - f1 * H1**2 - f2 * H2_**2 + f1 * f2 * (H1 - H2_)**2)

# Exact example at one instant, units 4 pi G = 1.
h1, h2, f = sp.Rational(2, 3), 0, sp.Rational(1, 2)
q1, q2 = sp.Rational(2, 9), sp.Rational(1, 9)        # q = 4 pi G rho/3
zero(h1**2 - 2 * q1)                                  # region 1 is critical
assert -q1 < 0 and -q2 < 0
accD = -f * q1 - (1 - f) * q2 + 2 * f * (1 - f) * (h1 - h2)**2
assert accD == sp.Rational(1, 18)
HD2 = (f * h1 + (1 - f) * h2)**2
assert HD2 == sp.Rational(1, 9) and 2 * (f * q1 + (1 - f) * q2) == sp.Rational(1, 3)

# Periodic case: the second invariant is a total divergence.
x = sp.symbols("x y z")
u = [sp.Function(f"u{i}")(*x) for i in range(3)]
I = sum(u[i].diff(x[i]) for i in range(3))
II = (I**2 - sum(u[j].diff(x[i]) * u[i].diff(x[j]) for i in range(3) for j in range(3))) / 2
flux = [u[i] * I - sum(u[j] * u[i].diff(x[j]) for j in range(3)) for i in range(3)]
zero(sum(flux[i].diff(x[i]) for i in range(3)) / 2 - II)

# Expansion rate from BBN: S^2 = 1 + (7/43)(N - 3); quoted N = 2.889 +- 0.229 (BBN only).
S2 = 1 + sp.Rational(7, 43) * (sp.Rational(2889, 1000) - 3)
dS2 = sp.Rational(7, 43) * sp.Rational(229, 1000)
assert round(float(S2), 3) == 0.982 and round(float(dS2), 3) == 0.037
Nnaive = 3 + (sp.Rational(1, 2) - 1) * sp.Rational(43, 7)
assert Nnaive == sp.Rational(-1, 14)                  # law without pressure source
assert Nnaive < sp.Rational(2889, 1000) - 5 * sp.Rational(229, 1000)
assert abs(S2 - 1) < dS2

# Curvature test: D = S_K(chi), c dchi = dz c/H  =>  (H D'/c)^2 = 1 - K D^2.
chi, K = sp.symbols("chi K", positive=True)
for DK, KK in ((sp.sin(sp.sqrt(K) * chi) / sp.sqrt(K), K), (sp.sinh(sp.sqrt(K) * chi) / sp.sqrt(K), -K), (chi, 0)):
    zero(DK.diff(chi)**2 - (1 - KK * DK**2))
print("PASS F05")
