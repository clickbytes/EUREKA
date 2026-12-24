"""F04: other laws with the same symmetry and conservation."""
import sympy as sp
from common import curvature, zero, nonzero

t = sp.symbols("t")
a = sp.Function("a")(t)
H = a.diff(t) / a
kap, alpha = sp.symbols("kappa alpha", positive=True)

# 1. Any H^2 = F(rho) with conservation implies an acceleration law.
rho, p = sp.Function("rho")(t), sp.Function("p")(t)
F = sp.Function("F")
h = sp.sqrt(F(rho))
hdot = h.diff(t).subs(rho.diff(t), -3 * h * (rho + p))
zero((hdot + h**2 - (F(rho) - sp.Rational(3, 2) * F(rho).diff(rho) * (rho + p))).doit())

# 2. Representation as a static exterior f(R) = 1 - R^2 F(3M/(4 pi R^3)).
R, M, G, rc, K, r = sp.symbols("R M G rho_c K r", positive=True)
Fq = lambda x: 8 * sp.pi * G * x / 3 * (1 - x / rc)
f = 1 - R**2 * Fq(3 * M / (4 * sp.pi * R**3))
E2 = 1 - K * r**2
ab = R / r
zero((E2 - f) / R**2 - (Fq(3 * M / (4 * sp.pi * R**3)) - K / ab**2))
assert sp.expand(f).coeff(R, -4) != 0
th, ph = sp.symbols("theta phi")
for func, vac in ((1 - 2 * M / R, True), (f, False)):
    g = sp.diag(-func, 1 / func, R**2, R**2 * sp.sin(th)**2)
    _, _, Ric, _ = curvature(g, [t, R, th, ph])
    assert (Ric == sp.zeros(4, 4)) is vac

# 3. Gauss-Bonnet, D = 4 spatial dimensions, flat.
x = sp.symbols("x1:5")
g = sp.diag(-1, a**2, a**2, a**2, a**2)
_, Riem, Ric, Rs = curvature(g, [t, *x])
n = 5
gi = g.inv()
# Lowered Riemann R_abcd; the metric is diagonal.
low = {k: g[k[0], k[0]] * v for k, v in Riem.items() if v != 0}

def contract(k):
    """R_abcd times g^bb g^cc g^dd."""
    return low[k] * gi[k[1], k[1]] * gi[k[2], k[2]] * gi[k[3], k[3]]

Riem2 = sum(low[k] * contract(k) * gi[k[0], k[0]] for k in low)
Ric2 = sum(Ric[i, i]**2 * gi[i, i]**2 for i in range(n))
GB = sp.simplify(Rs**2 - 4 * Ric2 + Riem2)
m = 0
T00 = (Rs * Ric[m, m]
       - 2 * gi[m, m] * Ric[m, m]**2
       - 2 * sum(low.get((m, i, m, i), 0) * gi[i, i]**2 * Ric[i, i] for i in range(n))
       + sum(low[k] * contract(k) for k in low if k[0] == m))
H00 = sp.simplify(gi[m, m] * (2 * T00 - g[m, m] * GB / 2))
zero(H00 + 12 * H**4)

# 4. Brans-Dicke flat dust: H^2 is proportional to rho^n with n != 1.
w = sp.symbols("omega", positive=True)
q = 2 * (w + 1) / (3 * w + 4)
s = 2 / (3 * w + 4)
A = t**q
phi = t**s
Hb = q / t
P = phi.diff(t) / phi
C = (3 * Hb**2 + 3 * Hb * P - w * P**2 / 2)          # equals 8 pi rho/phi
rb = sp.simplify(C * phi / (8 * sp.pi))
zero(sp.simplify(rb.diff(t) + 3 * Hb * rb))
zero(sp.simplify(phi.diff(t, 2) + 3 * Hb * phi.diff(t) - 8 * sp.pi * rb / (3 + 2 * w)))
zero(sp.simplify(2 * Hb.diff(t) + 3 * Hb**2 + w * P**2 / 2
                 + 2 * Hb * P + phi.diff(t, 2) / phi))
nexp = (3 * w + 4) / (3 * w + 3)
zero(sp.simplify(sp.expand_log(sp.log(Hb**2), force=True).diff(t)
                 - nexp * sp.diff(sp.log(rb), t)))
nonzero(nexp - 1)

# 5. R + alpha R^2: 00 equation, flat.
Hs = sp.Function("H")(t)
Rsc = 6 * (Hs.diff(t) + 2 * Hs**2)
fR, FR = Rsc + alpha * Rsc**2, 1 + 2 * alpha * Rsc
lhs = -3 * (Hs.diff(t) + Hs**2) * FR + fR / 2 + 3 * Hs * FR.diff(t)
zero(lhs - 3 * Hs**2 - 18 * alpha * (6 * Hs**2 * Hs.diff(t) - Hs.diff(t)**2 + 2 * Hs * Hs.diff(t, 2)))
# At rho = 0 the equation can be solved for H'' for any H != 0, H'.
h0, h1, h2 = sp.symbols("h0 h1 h2")
e = 3 * h0**2 + 18 * alpha * (6 * h0**2 * h1 - h1**2 + 2 * h0 * h2)
assert sp.solve(e, h2) and sp.diff(e, h2) == 36 * alpha * h0

# 6. Palatini R + alpha R^2, dust, flat.
x_ = sp.symbols("rho", positive=True)
Rm = kap * x_
FF = 1 + 2 * alpha * Rm
ff = Rm + alpha * Rm**2
Hh = sp.symbols("Hh")
Fdot = FF.diff(x_) * (-3 * Hh * x_)
effective = sp.factor(Hh + Fdot / (2 * FF))
zero(effective - Hh * (1 - alpha * kap * x_) / FF)
H2 = (2 * kap * x_ + Rm * FF - ff) / (6 * FF) * FF**2 / (1 - alpha * kap * x_)**2
zero(H2 - kap * x_ * (2 + alpha * kap * x_) * (1 + 2 * alpha * kap * x_) / (6 * (1 - alpha * kap * x_)**2))
zero(H2.subs(alpha, 0) - kap * x_ / 3)
nonzero(H2.diff(x_, 2))

# 7. Effective-fluid rewriting of any F (homogeneous histories only).
Gn = sp.symbols("G", positive=True)
rx = 3 * F(rho) / (8 * sp.pi * Gn) - rho
px = -rx - rx.diff(t) / (3 * H)
zero((rx + rho) * 8 * sp.pi * Gn / 3 - F(rho))
zero(rx.diff(t) + 3 * H * (rx + px))
# 8. Matching implies the interior radial equation.
tt, rr_, th2, ph2 = sp.symbols("t r theta2 phi2")
ai = sp.Function("a")(t)
g = sp.diag(-1, ai**2 / (1 - K * r**2), ai**2 * r**2, ai**2 * r**2 * sp.sin(th)**2)
_, _, Ric, Rsc4 = curvature(g, [t, r, th, ph])
zero(Ric[1, 1] / g[1, 1] - Rsc4 / 2 + (ai * (ai.diff(t)**2 + K)).diff(t) / (ai**2 * ai.diff(t)))
# Surface layer countermodel: a = t/t0 (H = 1/t) with rho = 3M/(4 pi t^3 r^3).
nonzero(1 / t**2 - 8 * sp.pi * G * (3 * M / (4 * sp.pi * t**3)) / 3)
print("PASS F04")
