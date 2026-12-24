"""R320: ceilings on the drift of u = ln(v/Lambda). Numbers only; no simulation."""
from math import sqrt, log, pi
import sympy as sp

# --- free-fall factor, canonical phi in reduced Planck units (M^-2 = 8 pi G)
G, m, r, ae = sp.symbols("G m r ae")
M2 = 1 / (8 * sp.pi * G)
phi = -ae * m / (4 * sp.pi * M2 * r)          # M^2 lap(phi) = ae*m*delta
assert sp.simplify(phi + 2 * ae * G * m / r) == 0   # so eta = 2 ae (a_A - a_B)

# --- link d ln Lambda = (2/9) d ln v
f, up = sp.symbols("f up")
lnv = sp.Rational(9, 7) * up
alpha = sp.Rational(2, 9) * lnv + sp.Rational(7, 9) * f * lnv
assert sp.simplify(alpha - (sp.Rational(2, 7) + f) * up) == 0

ETA = abs(-1.5e-15) + 2 * sqrt(2.3**2 + 1.5**2) * 1e-15   # MICROSCOPE, |central|+2 sigma
assert 6.9e-15 < ETA < 7.1e-15
DF = 2.83e-3                                   # |f_Ti - f_Pt|, DD charges
FE = (0.30 - 2 / 9) * 9 / 7                    # from a_N = 0.30
C = 2 / 7 + FE                                 # source charge / u'
assert abs(FE - 0.10) < 0.001
H0 = 67.4 / 3.0857e19 * 3.156e7                # per year
CLOCK = 1.04e-16                               # R316

def umax(c, df=DF):
    return sqrt(ETA / (2 * c * df))

def flow(om, w1):
    return sqrt(3 * om * w1)

u_link, u_vonly = umax(C), umax(FE)
print(f"H0={H0:.3e}/yr  eta={ETA:.2e}  source charge/u'={C:.3f}")
print(f"u'max linked {u_link:.3e}; only v at fixed Lambda {u_vonly:.3e}")
print(f"independent: |u' * alpha_E| <= {ETA/(2*DF):.3e}")
cases = [("H0 only, V>=0, flat", sqrt(6)), ("1+w=1.0, Om=0.7", flow(.7, 1.0)),
         ("1+w=0.51 (Union3 +2s)", flow(.7, .51)), ("1+w=0.27 (Pantheon+ +2s)", flow(.7, .272)),
         ("1+w=0.034 (Planck const w)", flow(.7, .034))]
for name, p in cases:
    d = u_link * p * H0
    print(f"  {name:28s} phi'<={p:.3f}  linked {d:.2e}/yr ({d/CLOCK:.2f} clock)  only-v {u_vonly*p*H0:.2e}")
abs_ceiling = u_link * sqrt(6) * H0
assert 2.9e-16 < abs_ceiling < 3.2e-16
assert 1.7e-16 < u_link * flow(.7, 1) * H0 < 1.9e-16

# total shift, constant slope
for name, z in [("since recombination", 1090), ("since helium, z=3e8", 3e8), ("quasars z=4", 4)]:
    N = log(1 + z)
    print(f"{name}: N={N:.2f}  |du|<={u_link*sqrt(6)*N:.2e}")
assert u_link * sqrt(6) * log(1091) < 4e-5 < 1.9e-2

# pure kinetic field, V=0, no matter drive: Om_K(z)=Om_K0 (1+z)^6/E^2 <= 1
Or, Om, z = 9.2e-5, 0.315, 3e8
ok0 = (Om * (1 + z)**3 + Or * (1 + z)**4) / (1 + z)**6
print(f"free kinetic: Om_K0<={ok0:.1e}, phi'0<={sqrt(6*ok0):.1e}")

# two sources of different composition (DD eq. 73 for He and Earth; H set to fp; estimate)
def Q(A, Z):
    return 0.093 - 0.036 / A**(1/3) - 0.02 * (A - 2*Z)**2 / A**2 - 1.4e-4 * Z*(Z-1) / A**(4/3)
assert abs((Q(48, 22) - Q(195, 78)) + DF) < 3e-4
dBeTi = Q(48, 22) - Q(9, 4)
fS = 0.74 * 0.048 + 0.26 * Q(4, 2)    # proton: fp, no volume binding term
dSE = fS - Q(40, 18)          # rough Earth mean nucleus
eta_sun = (3.1 + 2 * 4.7) * 1e-13
u2 = sqrt((eta_sun / (2 * dBeTi) + ETA / (2 * DF)) / abs(dSE))   # any alpha_E
assert -0.030 < dSE < -0.027 and 5.5e-5 < u2 < 5.8e-5
print(f"two-source: df_BeTi={dBeTi:.4f} fS-fE={dSE:.4f} u'<={u2:.1e}; drift<={u2*sqrt(6)*H0:.1e}/yr")

# oscillating field clustered at the Earth (local dark matter 0.4 GeV/cm^3, memory)
rc = 1.054e-5 * 0.674**2          # GeV/cm^3
loc = u_link * sqrt(6 * 0.4 / rc) * H0
print(f"local clustered field amplitude ceiling {loc:.1e}/yr")

# thorium
print(f"Th-229 (K_q~1e4): ceiling gives {abs_ceiling*1e4:.1e}/yr fractional")

# Cauchy-Schwarz in field space, and the negative control
g = sp.Matrix([1, 0]); Df = -DF
beta_linked = sp.Rational(2, 7) * g + 0.1 * g
assert abs(float(2 * beta_linked.dot(g) * Df)) > 0
beta_orth = sp.Matrix([0, 1])
# negative control: source charge orthogonal to grad u -> eta = 0 although |grad u| = 1
assert 2 * beta_orth.dot(g) * Df == 0
print("negative control: orthogonal source charge gives eta=0 for |grad u|=1; ceiling fails")
# second control: quadratic coupling, zero slope today, large past shift
k, p0, dp = 1.0, 0.0, 1.0
assert k * p0 == 0 and k * dp**2 / 2 > u_link * sqrt(6) * log(1091)
print("PASS R320")
