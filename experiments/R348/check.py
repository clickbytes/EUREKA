"""R348 exact checks. Rational arithmetic; pi enters only through rational bounds."""
from fractions import Fraction as F

ALPHA = F(7297352569, 10**12)           # standard value, source not opened
PI = F(314159265358979, 10**14)
e17 = F(1, 10**17)

# F02: strong scale from heavy-quark thresholds (one loop)
b = lambda nf: 11 - F(2 * nf, 3)
r_L = F(0)                               # d ln Lambda_6 / d ln v
for nf in (6, 5, 4):                     # integrate out t, b, c
    r_L = (b(nf) * r_L + (b(nf - 1) - b(nf))) / b(nf - 1)
assert r_L == F(2, 9)

# F02: alpha from charged thresholds; d ln alpha / d ln v = (alpha/2pi) * S
fer = lambda nq2: F(4, 3) * nq2
lept, heavy, light, W = fer(3), fer(3 * (F(4, 9) + F(1, 9) + F(4, 9))), fer(3 * (F(4, 9) + F(1, 9) + F(1, 9))), F(-7)
S = lambda r: lept + heavy + light * r + W
assert S(r_L) == F(43, 27)               # R301; Dent-Stern-Wetterich eq. (41)
assert S(0) == 1                         # low-energy theorem without light quarks: alpha/2pi
# Piazza-Pospelov eq. (11): (alpha/6pi)(x - 21/4), here x = 6 -> alpha/8pi = S(0)*alpha/8pi
assert F(1, 6) * (6 - F(21, 4)) == F(1, 8) * S(0)
# on-shell h -> gamma gamma uses W and top only: opposite sign
assert W + fer(3 * F(4, 9)) == F(-47, 9)
# all thresholds at r = 1 must equal the high-energy SM: (5/3)(41/10) - 19/6
assert S(1) == F(5, 3) * F(41, 10) - F(19, 6) == F(11, 3)
# negative control: forget the W and both checks fail
assert S(1) - W != F(11, 3) and S(r_L) - W != F(43, 27)

xr = 1 - r_L                             # x = d ln(v/Lambda) = xr * d ln v
assert xr == F(7, 9) and r_L / xr == F(2, 7)
c = lambda r: ALPHA / (2 * PI) * S(r) / xr        # d ln alpha = c * x
assert abs(c(r_L) - F(2378, 10**6)) < F(1, 10**6)

# F03
s, kap = F(48, 1000), F(2, 1000)
slope = (1 - s + kap) + F(878, 100) * c(r_L)      # R = -slope * x
assert abs(slope - F(9749, 10**4)) < F(1, 10**4)
up = lambda cen, sig: abs(cen) + 2 * sig
x_cs, sx_cs = F(31, 10) * e17 / slope, F(34, 10) * e17 / slope
# one proton quark fraction everywhere: s = 0.048 (STO N5, R346); 0.093 is a sensitivity row only
a, sa = F(18, 10**20), F(25, 10**20)
x_al, sx_al = a / c(r_L), sa / c(r_L)
B_cs, B_al = up(x_cs, sx_cs), up(x_al, sx_al)
assert F(101, 100) < B_cs * 10**16 < F(102, 100)
assert F(285, 100) < B_al * 10**16 < F(287, 100)
assert F(28, 10) < B_al / B_cs < F(29, 10)
w1, w2 = 1 / sx_cs**2, 1 / sx_al**2
xm = (x_cs * w1 + x_al * w2) / (w1 + w2)
B_both2 = 4 / (w1 + w2)
assert (B_both2 > (F(100, 100) / 10**16 - xm)**2) and (B_both2 < (F(103, 100) / 10**16 - xm)**2)
sig_needed = B_cs * c(r_L) / 2
assert F(12, 10) < sig_needed * 10**19 < F(121, 100)
for r, lo, hi in ((0, 1.49e-3, 1.50e-3), (F(11, 18), 3.9e-3, 4.0e-3), (1, 5.4e-3, 5.5e-3)):
    assert lo < float(c(r)) < hi
    print(f"r_h={float(r):.2f} c={float(c(r)):.3e} R/a={-float((1-s+kap)/c(r)+F(878,100)):.0f}"
          f" x_bound_from_alpha={float(up(a, sa)/c(r)):.2e}")
def a_range(k):   # 2 sigma interval of d ln alpha/dt predicted from E3/Cs, coupling k
    sl = (1 - s + kap) + F(878, 100) * k
    ends = [k * (F(31, 10) * e17 + q * 2 * F(34, 10) * e17) / sl for q in (-1, 1)]
    return min(ends), max(ends)
print("x from E3/Cs", float(x_cs), float(sx_cs), float(B_cs))
print("x from alpha", float(x_al), float(sx_al), float(B_al), "combined", float(xm), float(B_both2)**0.5)
for r in (0, r_L, 1):
    print("alpha interval", float(r), [float(v) for v in a_range(c(r))])
lo_, hi_ = a_range(c(r_L))
assert -F(91, 10**21) < lo_ < -F(89, 10**21) and F(23, 10**20) < hi_ < F(25, 10**20)
x_of = lambda k, q=s: F(99, 10) * e17 / ((1 - q + kap) + F(878, 100) * k)   # |c|+2sigma of x
assert F(1035, 10**19) < F(99, 10) * e17 / (1 - s + kap) < F(1040, 10**19)   # alpha fixed: R346's 1.04e-16
assert F(1010, 10**19) < x_of(c(r_L)) < F(1020, 10**19)                       # portal
assert F(105, 10**18) < x_of(c(r_L), F(93, 1000)) < F(107, 10**18)            # portal, s = 0.093

# gluon-coupled scalar: v, Yukawas, high-scale alpha fixed, Lambda moves. x = -d ln Lambda.
# Only light hadrons move: d ln m_h = t d ln Lambda, t = 1 (central), 1/2 (pion-like)
cg = lambda t: -ALPHA / (2 * PI) * light * t
assert light == F(8, 3) and cg(1) == -4 * ALPHA / (3 * PI) and abs(cg(1) + F(31, 10**4)) < F(1, 10**5)
# same one-parameter hadron model reproduces the portal r_h = 2/9, 11/18, 1
assert [t * r_L + (1 - t) for t in (1, F(1, 2), 0)] == [F(2, 9), F(11, 18), 1]
for t in (1, F(1, 2)):
    k = cg(t)
    ratio = -(1 - s + kap) / k - F(878, 100)                  # R / (d ln alpha/dt)
    xa = up(a, sa) / abs(k)
    print(f"gluon t={float(t)} c={float(k):.3e} slope={float(1-s+kap+F(878,100)*k):.4f} x_bound={float(x_of(k)):.3e}"
          f" R/a={float(ratio):.0f} x_from_alpha={float(xa):.2e} alpha_interval={[float(v) for v in a_range(k)]}")
assert F(106, 10**18) < x_of(cg(1)) < F(108, 10**18) and 295 < -(1 - s + kap) / cg(1) - F(878, 100) < 305
assert F(105, 10**18) < x_of(cg(F(1, 2))) < F(106, 10**18) and 600 < -(1 - s + kap) / cg(F(1, 2)) - F(878, 100) < 615
# common nucleon mass in Planck units: a_N = (2/7 + s) x
aN = F(2, 7) + s
print("x from lunar", float(F(121, 100) / 10**14 / aN))

# F04: d = d ln v / d(kappa phi), kappa = sqrt(4 pi G)
alpha_E = (r_L + s * xr)                 # universal coupling / d
d2 = F(25, 10**13) / (xr * alpha_E)       # STO N2 (MICROSCOPE) slope 2.5e-12
d = float(d2) ** 0.5
assert F(123, 10**13) < d2 < F(125, 10**13)
kmh2 = (4 * float(PI)) ** 0.5 / 1.22e19 * 125.2**2 * 1e9   # eV
H0 = 7.16e-11                                              # per year
xmax = float(xr) * d * (1.5 * 0.7) ** 0.5 * H0             # times sqrt(1+w)
print("d_max", d, "A_max/eV", d * kmh2, "x ceiling/sqrt(1+w)", xmax)
m_lin = 3e-24                                              # eV, about hbar / 7 yr
x_nat = float(xr) * (m_lin / kmh2) * 7.3e-11
A_need = 1e-16 / (float(xr) * 7.36e-11) * kmh2            # for x = 1e-16 per year, 1+w = 1
print("natural d", m_lin / kmh2, "x", x_nat, "A needed/eV", A_need, "A/m", A_need / m_lin,
      "tree tuning A^2/(2 lambda m^2)", A_need**2 / (0.26 * m_lin**2))
assert 1.9e-16 < xmax < 2.1e-16 and x_nat < 1e-28
assert 6e-12 < A_need < 1.6e-11 and A_need / m_lin > 1e12 and 1e25 < A_need**2 / (0.26 * m_lin**2) < 1e26
print("PASS R348")
