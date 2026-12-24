"""Independent exact checks for the R286 review. No author code, no live register."""
import json
import subprocess
from pathlib import Path

import sympy as sp

x, y, z, t, c, V, nu, k = sp.symbols("x y z t c V nu k")


def square(fx, fy):
    """Counterclockwise integral of (fx, fy) round the unit square."""
    return sp.integrate(fx.subs(y, 0), (x, 0, 1)) + sp.integrate(fy.subs(x, 1), (y, 0, 1)) \
        - sp.integrate(fx.subs(y, 1), (x, 0, 1)) - sp.integrate(fy.subs(x, 0), (y, 0, 1))


def curl(ax, ay):
    return sp.simplify(sp.diff(ay, x) - sp.diff(ax, y))


# F01: baroclinic, anisotropic inertia, moving vortex
rho, p = 1 + x, 1 + y
assert square(sp.Integer(0), -1 / rho) == sp.Rational(1, 2)
h = x * y
assert curl(-sp.diff(h, x), -sp.diff(h, y) / 2) == sp.Rational(1, 2)
q = 1 + (x - t)**2 + y**2
ux, uy = 1 - y / q, (x - t) / q
th = sp.symbols("th")
on = {x: sp.cos(th), y: sp.sin(th), t: 0}
assert sp.simplify(-ux.subs(on) * sp.sin(th) + uy.subs(on) * sp.cos(th)
                   - (sp.Rational(1, 2) - sp.sin(th))) == 0
Pr = -1 / (2 * q)  # pressure of the translating vortex, unit density
for comp, var in ((ux, x), (uy, y)):
    res = sp.diff(comp, t) + ux * sp.diff(comp, x) + uy * sp.diff(comp, y) + sp.diff(Pr, var)
    assert sp.simplify(res) == 0

# F02/F01 ISP and ACT model: the viscous shear flow heats parcels unevenly
u_sh = sp.exp(-nu * t) * sp.sin(x)
assert sp.simplify(sp.diff(u_sh, t) - nu * sp.diff(u_sh, x, 2)) == 0
heating = nu * sp.diff(u_sh, x)**2  # rate of viscous dissipation per unit mass
assert sp.simplify(sp.diff(heating, x)) != 0  # parcel entropy is not kept (ADB fails)

# A repair for ACT: a stress of local fields, no heating assumed, not from an action
r = 2 + x + x * y + y**2
rx, ry = sp.diff(r, x), sp.diff(r, y)
fx = (sp.diff(rx * rx, x) + sp.diff(rx * ry, y)) / r
fy = (sp.diff(ry * rx, x) + sp.diff(ry * ry, y)) / r
assert curl(fx, fy).subs({x: 0, y: 0}) != 0

# F03: p = eps/3 (barotropic in eps) with independent particle density
p = 1 + y
eps, n = 3 * p, 1 + x
hn = (eps + p) / n                       # enthalpy per particle
idx = p**sp.Rational(1, 4)               # index with d ln f = dp/(eps+p)


def rate(w):
    """d/dtau of the loop integral of w u_mu at an instant of rest (c = 1)."""
    ax, ay = -sp.diff(p, x) / (eps + p), -sp.diff(p, y) / (eps + p)
    return (sp.simplify(w * ax + sp.diff(w, x)), sp.simplify(w * ay + sp.diff(w, y)))


assert rate(idx) == (0, 0)                                  # index: conserved
assert sp.simplify(square(*rate(hn))) == sp.Rational(1, 2)  # enthalpy per particle: not

# F04: Galilean covariance of d_t u + c u u_x for the two transformation rules
U, Ut, Ux = sp.symbols("U Ut Ux")


def defect(shift):
    """u'(x,t) = u(x+Vt,t) - shift, so u'_t = Ut + V Ux and u'_x = Ux."""
    return sp.expand((Ut + V * Ux) + c * (U - shift) * Ux - (Ut + c * U * Ux))


assert sp.simplify(defect(V / c)) == 0                   # covariant for every c
assert sp.simplify(defect(V) - (1 - c) * V * Ux) == 0    # u a velocity: needs c = 1
assert defect(V).subs(c, 2) != 0  # the NWT countermodel (MVL kept) breaks boost covariance

# F02: ADB model, second derivative of the circulation
assert square(sp.Integer(0), 1 + x) == 1

# F04 counts from the pinned commit only
root = Path(__file__).resolve().parents[2]
raw = subprocess.run(["git", "-C", str(root), "show", "1394edc:reconstruction/premises.json"],
                     capture_output=True, text=True, check=True).stdout
d = json.loads(raw)
used = {key: [name for name, law in d["laws"].items() if key in law["verdicts"]]
        for key in ("ADV", "INC", "GIL", "NWT")}
assert used == {"ADV": ["FR41"], "INC": ["FR41"], "GIL": ["FR28"], "NWT": ["FR45"]}
assert (len(d["laws"]), len(d["premises"])) == (50, 292)
assert d["premises"]["ADV"]["class"] == "law" and "MVL" not in d["premises"]

# Second round.
# The ACT countermodel a = -grad h + lam (curl u) x u is the transport at speed (1-lam) u.
lam = sp.symbols("lam")
a1, a2 = sp.Function("u1")(x, y), sp.Function("u2")(x, y)
om = sp.diff(a2, x) - sp.diff(a1, y)
for comp, var, cross in ((a1, x, -om * a2), (a2, y, om * a1)):
    adv = a1 * sp.diff(comp, x) + a2 * sp.diff(comp, y)
    grad = sp.diff((a1**2 + a2**2) / 2, var)
    assert sp.simplify((adv - lam * cross) - ((1 - lam) * adv + lam * grad)) == 0

# MVL half (a): momentum u, matter moving with c u, loop carried with u: rate (1 - c).
s1, s2 = y, x**2
assert sp.expand(square((1 - c) * (s1 * sp.diff(s1, x) + s2 * sp.diff(s1, y)),
                        (1 - c) * (s1 * sp.diff(s2, x) + s2 * sp.diff(s2, y)))) == 1 - c

# The first stress model: principal part about a density gradient g gives
# omega^2 = -2 i kappa (g.k) k^2 / rho0 times rho0, so the growth rate is unbounded.
kap, g1, g2, k1, k2, r0 = sp.symbols("kappa g1 g2 k1 k2 r0", positive=True)
K, G = sp.Matrix([k1, k2]), sp.Matrix([g1, g2])
dr = sp.Symbol("dr")
force = kap / r0 * (G * (-K.dot(K)) + K * (-G.dot(K))) * dr   # Delta(dr) g + (g.grad) grad dr
rho_tt = -r0 * sp.I * K.dot(force)
assert sp.simplify(rho_tt - 2 * sp.I * kap * G.dot(K) * K.dot(K) * dr) == 0

print("PASS R286 independent review checks")
