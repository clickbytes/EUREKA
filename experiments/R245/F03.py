"""F03: pressure, constant term, spatial curvature."""
import sympy as sp
from common import curvature, zero, nonzero

t = sp.symbols("t")
G, K, Lam, w = sp.symbols("G K Lambda w")
a = sp.Function("a")(t)
rho = sp.Function("rho")(t)
p = sp.Function("p")(t)          # pressure divided by c^2
H = a.diff(t) / a
cons = {rho.diff(t): -3 * H * (rho + p)}

acc = a * (-4 * sp.pi * G * (rho + 3 * p) / 3 + Lam / 3)
I = a.diff(t)**2 - 8 * sp.pi * G * rho * a**2 / 3 - Lam * a**2 / 3
zero(I.diff(t).subs(cons).subs(a.diff(t, 2), acc))
# Converse: derivative of the constraint factorises as 2 adot * (acceleration residual).
zero(I.diff(t).subs(cons) - 2 * a.diff(t) * (a.diff(t, 2) - acc))
# Static branch: constraint holds, acceleration law does not.
r0, p0, a0 = sp.symbols("r0 p0 a0", positive=True)
kap = 8 * sp.pi * G * r0 * a0**2 / 3
zero(0 - (8 * sp.pi * G * r0 * a0**2 / 3 - kap))
nonzero((-4 * sp.pi * G * (r0 + 3 * p0) / 3).subs(p0, 0))

# Law without the pressure source, radiation.
C, R0 = sp.symbols("C R0", positive=True)
rr = R0 / a**4
naive = a.diff(t)**2 - 4 * sp.pi * G * rr * a**2 / 3 - C
zero(naive.diff(t).subs(a.diff(t, 2), -4 * sp.pi * G * rr * a / 3))
good = a.diff(t)**2 - 8 * sp.pi * G * rr * a**2 / 3 - C
nonzero(good.diff(t).subs(a.diff(t, 2), -4 * sp.pi * G * rr * a / 3))
# Without conservation (rho constant, p = rho/3) the sign of the source term differs.
J = a.diff(t)**2 + 8 * sp.pi * G * r0 * a**2 / 3
zero(J.diff(t).subs(a.diff(t, 2), -8 * sp.pi * G * r0 * a / 3))

# Einstein tensor of FLRW in D = 2, 3, 4 spatial dimensions (c = 1).
def einstein(D):
    ang = sp.symbols(f"q1:{D}")
    r = sp.symbols("r")
    diag = [-1, a**2 / (1 - K * r**2)]
    f = a**2 * r**2
    for i in range(D - 1):
        diag.append(f)
        f = f * sp.sin(ang[i])**2
    g = sp.diag(*diag)
    _, _, Ric, R = curvature(g, [t, r, *ang])
    E00 = sp.simplify(Ric[0, 0] / g[0, 0] - R / 2)
    E11 = sp.simplify(Ric[1, 1] / g[1, 1] - R / 2)
    return E00, E11

for D in (2, 3, 4):
    E00, E11 = einstein(D)
    zero(E00 + sp.Rational(D * (D - 1), 2) * (H**2 + K / a**2))
    zero(E11 + (D - 1) * a.diff(t, 2) / a + sp.Rational((D - 1) * (D - 2), 2) * (H**2 + K / a**2))
    # G^0_0 = -8 pi G rho, G^1_1 = 8 pi G p
    H2 = 16 * sp.pi * G * rho / (D * (D - 1))
    add = -8 * sp.pi * G * ((D - 2) * rho + D * p) / (D * (D - 1))
    zero((D - 1) * add + sp.Rational((D - 1) * (D - 2), 2) * H2 + 8 * sp.pi * G * p)
print("PASS F03")
