"""Independent checks for the R246 review. Exact arithmetic. hbar = c = k = 1."""
import sympy as sp

r, x, T, a, al, G = sp.symbols("r x T a alpha G", positive=True)

# 1. 2D massless model: <T_uu> = t_u + (2 f f'' - f'^2)/(192 pi), same form for v.
f = a * x + sp.Symbol("b") * x**2
stress = lambda t: t + (2 * f * f.diff(x, 2) - f.diff(x) ** 2) / (192 * sp.pi)
hh = a**2 / (192 * sp.pi)
assert sp.solve(stress(sp.pi * T**2 / 12).subs(x, 0), T) == [a / (4 * sp.pi)]
# Unruh state: stationary, regular on the future horizon (t_u = hh), singular on the past one (t_v = 0)
assert stress(hh).subs(x, 0) == 0 and stress(0).subs(x, 0) != 0

# 2. 4D regularised Gauss-Bonnet (scalar-tensor, G = 1): a D = 4 model with S != A/4.
# f = 1 + r^2/(2 alpha) (1 - s), s = sqrt(1 + 8 alpha M / r^3)
rh, Mh = sp.symbols("rh Mh", positive=True)
s = sp.sqrt(1 + 8 * al * Mh / r**3)
f4 = 1 + r**2 / (2 * al) * (1 - s)
M4 = (rh**2 + al) / (2 * rh)
root = 1 + 2 * al / rh**2                                       # value of s on the horizon
assert sp.simplify(root**2 - (1 + 8 * al * M4 / rh**3)) == 0
assert sp.simplify(1 + rh**2 / (2 * al) * (1 - root)) == 0      # f(rh) = 0
S = sp.Symbol("S", positive=True)
fp = f4.diff(r).subs(s, S).subs({Mh: M4, S: root}).subs(r, rh)
dS = sp.simplify(sp.diff(M4, rh) / (fp / (4 * sp.pi)))
assert sp.simplify(dS - (2 * sp.pi * rh + 4 * sp.pi * al / rh)) == 0   # S = pi r^2 + 4 pi alpha ln r
assert sp.simplify(dS - 2 * sp.pi * rh) != 0

# 3. 5D Gauss-Bonnet: Wald (mass independent) agrees with the first law using the imported mass
area = 2 * sp.pi**2 * rh**3
wald = area / (4 * G) * (1 + 2 * al * 6 / rh**2)
M5 = 3 * sp.pi * (rh**2 + 2 * al) / (8 * G)
T5 = rh / (2 * sp.pi * (rh**2 + 4 * al))
assert sp.simplify(sp.diff(wald, rh) - sp.diff(M5, rh) / T5) == 0

# 4. A constant S0 does not cancel in a merger: dS = S(f) - S(1) - S(2) = dA/4 - S0
A1, A2, Af, S0 = sp.symbols("A1 A2 Af S0")
assert sp.expand((Af / 4 + S0) - (A1 / 4 + S0) - (A2 / 4 + S0) - ((Af - A1 - A2) / 4 - S0)) == 0

# 5. GW250114 central values: total area grows but sqrt(area) falls
m1, m2, mf, chi = sp.Rational(336, 10), sp.Rational(322, 10), sp.Rational(627, 10), sp.Rational(68, 100)
area_k = lambda m, c: m**2 * (1 + sp.sqrt(1 - c**2))          # times 8 pi
a1, a2, af = area_k(m1, 0), area_k(m2, 0), area_k(mf, chi)
assert bool(af > a1 + a2)
assert bool(sp.sqrt(af) < sp.sqrt(a1) + sp.sqrt(a2))          # S ~ sqrt(A) would fall
# the sign of A^p flips between p = 0.60 and p = 0.62 (50-digit evaluation)
gap = lambda p: (af**p - a1**p - a2**p).evalf(50)
assert gap(sp.Rational(60, 100)) < 0 < gap(sp.Rational(62, 100))

# 6. Entropy density F: second derivative at a stationary shear-free point, any D
D, F, F1, F2, R = sp.symbols("D F F1 F2 R")
th = -F1 / F
assert sp.simplify(F2 + F1 * th + F * (-th**2 / (D - 2) - R) + th * (F * th + F1)
                   - (F2 - F * R - (D - 1) * F1**2 / ((D - 2) * F))) == 0
# the omega = -3/2 witness is Palatini R + R^2/(4 mu); in vacuum it gives F = 1
mu, Rr = sp.symbols("mu R", positive=True)
fR = Rr + Rr**2 / (4 * mu)
Fv = sp.diff(fR, Rr)
V = sp.expand(Rr * Fv - fR)
assert sp.simplify(V - mu * (Fv - 1) ** 2) == 0
assert sp.solve(2 * mu * (F - 1) ** 2 - F * 2 * mu * (F - 1), F) == [1]
# V proportional to F^2 makes the trace condition identically zero: matter must be traceless
assert sp.simplify(2 * F**2 - F * sp.diff(F**2, F)) == 0
# Second round.
# 7. 4D witness, reduced equation (19) of arXiv:2003.11552: (r phi' - 1)^2 f = lambda r^2 exp(-2 phi) + 1.
# lambda = 0: the scalar has d phi / d rho = (sqrt(f) -+ 1)/r, nonzero at the bifurcation surface.
# lambda = -1/l^2: phi = log(r cosh(psi)/l), psi' = 1/(r sqrt(f)), solves it for the same metric.
psi, q, l = sp.symbols("psi q l", positive=True)                # q = sqrt(f)
dphi = 1 / r + sp.tanh(psi) / (r * q)
rhs = -(1 / l**2) * r**2 / (r * sp.cosh(psi) / l) ** 2 + 1
assert sp.simplify(((r * dphi - 1) ** 2 * q**2 - rhs).rewrite(sp.exp)) == 0
assert sp.limit(q * (1 - 1 / q) / r, q, 0) == -1 / r            # lambda = 0 kink
# cosh(psi) holds only even powers of psi ~ sqrt(r - rh), so it is smooth in r at the horizon
assert all(k % 2 == 0 for (k,), _ in sp.Poly(sp.cosh(psi).series(psi, 0, 9).removeO(), psi).terms())

# 8. S = A/4 - 1: every merger with dA >= 0 gains entropy; formation needs S_matter <= A/4 - 1
dA = sp.Symbol("dA", nonnegative=True)
assert (dA / 4 - (-1)).is_positive
A = sp.Symbol("A", positive=True)
assert sp.limit(A / 4 - 1 - A ** sp.Rational(3, 4), A, sp.oo) == sp.oo   # radiation-like matter entropy
print("PASS R246 review")
