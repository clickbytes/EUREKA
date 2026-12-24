"""Independent exact checks for R219, written from the reviewer's own derivation.

Coordinates (x0, x, y, z) in metres, signature (-,+,+,+).
"""
from functools import lru_cache

import sympy as sp

t, x, y, z = X = sp.symbols("x0 x y z", real=True)
ETA = sp.diag(-1, 1, 1, 1)
xi, w = sp.symbols("xi w", real=True)
ell, hbar, c, M = sp.symbols("ell hbar c M", positive=True)


def zero(expr):
    out = sp.simplify(sp.powsimp(sp.expand(expr), force=False))
    assert out == 0, out


class Conformal:
    """Metric Omega^2 eta with connection and curvature from Christoffel symbols."""

    def __init__(self, omega):
        g = omega**2 * ETA
        self.inv = sp.diag(*[1 / g[i, i] for i in range(4)])
        d = lambda i, j, k: sp.diff(g[i, j], X[k])
        self.G = [[[sp.cancel(self.inv[a, a] * (d(a, b, e) + d(a, e, b) - d(b, e, a)) / 2)
                    for e in range(4)] for b in range(4)] for a in range(4)]
        G = self.G
        ric = [sum(sp.diff(G[a][i][i], X[a]) - sp.diff(G[a][i][a], X[i])
                   + sum(G[a][a][b] * G[b][i][i] - G[a][i][b] * G[b][a][i]
                         for b in range(4))
                   for a in range(4)) for i in range(4)]
        self.R = sp.simplify(sum(self.inv[i, i] * ric[i] for i in range(4)))

    def box(self, f):
        return sum(self.inv[i, i] * (sp.diff(f, X[i], 2)
                   - sum(self.G[a][i][i] * sp.diff(f, X[a]) for a in range(4)))
                   for i in range(4))


def flat_box(f):
    return sum(ETA[i, i] * sp.diff(f, X[i], 2) for i in range(4))


def f01_operator():
    psi = sp.Function("psi")(*X)
    m2 = sp.Function("m2")(*X)          # (m c / hbar)^2
    mu2 = sp.symbols("mu2", positive=True)
    profiles = [sp.Function("T", positive=True)(t),      # general time dependent
                sp.Function("Z", positive=True)(z),      # general spatial
                sp.Function("N", positive=True)(t, z)]   # mixed
    for om in profiles:
        geo = Conformal(om)
        q = flat_box(om) / om
        zero(geo.R + 6 * q / om**2)
        zero(geo.box(psi / om) - (flat_box(psi) - q * psi) / om**3)
        old = flat_box(psi) - m2 * psi
        new = geo.box(psi / om) - xi * geo.R * psi / om - mu2 * psi / om
        res = m2 - mu2 * om**2 + (6 * xi - 1) * q
        zero(om**3 * new - old - res * psi)
        # Negative control: the opposite residual sign fails.
        bad = m2 - mu2 * om**2 - (6 * xi - 1) * q
        assert sp.simplify(om**3 * new - old - bad * psi) != 0
    # Weight Omega^w leaves a first-order term 2(w+1) eta(dOmega, dpsi)/Omega.
    om = profiles[2]
    geo = Conformal(om)
    cross = sum(ETA[i, i] * sp.diff(om, X[i]) * sp.diff(psi, X[i]) for i in range(4)) / om
    potential = geo.box(om**w) * om**(2 - w)
    zero(geo.box(om**w * psi) * om**(2 - w)
         - flat_box(psi) - 2 * (w + 1) * cross - potential * psi)


def f02_f03_wave():
    A = sp.Function("A", positive=True)(t, z)
    S = sp.Function("S", real=True)(t, z)
    om = sp.Function("O", positive=True)(t, z)
    psi = A * sp.exp(sp.I * S / hbar)
    p = [sp.diff(S, q) for q in X]
    p2 = sum(ETA[i, i] * p[i]**2 for i in range(4))
    div = sum(ETA[i, i] * sp.diff(A**2 * p[i], X[i]) for i in range(4))
    zero(flat_box(psi) / psi - (flat_box(A) / A - p2 / hbar**2 + sp.I * div / (hbar * A**2)))
    # Current from the bilinear, also after the conformal map.
    cur = lambda f, fc, i: hbar / (2 * sp.I) * (fc * sp.diff(f, X[i]) - f * sp.diff(fc, X[i]))
    psic = A * sp.exp(-sp.I * S / hbar)
    for i in (0, 3):
        zero(cur(psi, psic, i) - A**2 * p[i])
        zero(cur(psi / om, psic / om, i) - A**2 * p[i] / om**2)
    j = [ETA[i, i] * A**2 * p[i] / om**4 for i in range(4)]
    dens = sum(sp.diff(om**4 * j[i], X[i]) for i in range(4))
    zero(dens - div)

    # Differentiated shell: p^nu d_nu p_mu = d_mu (p^2) / 2.
    for mu in range(4):
        zero(sum(ETA[i, i] * p[i] * sp.diff(p[mu], X[i]) for i in range(4))
             - sp.diff(p2, X[mu]) / 2)

    # Small correction does not bound its gradient.
    eps = sp.symbols("eps", positive=True)
    Q = eps * sp.sin(z / eps**2)
    assert sp.diff(Q, z).subs(z, 0) == 1 / eps


def f04_species():
    om = sp.exp(z / ell)
    D = sp.symbols("D", real=True)
    W = flat_box(om) / om
    assert W == ell**-2
    refs = [M, 2 * M]
    B = D * hbar**2 / c**2 * W
    length = hbar / (M * c)
    m2 = [r**2 * om**2 + B.subs(ell, length) for r in refs]
    for r, val in zip(refs, m2):
        zero(val.subs(ell, length) - r**2 * sp.exp(2 * z / length) - D * M**2)
    # Reference masses are not the source masses at Omega = 1 unless D = 0.
    zero((m2[0].subs(ell, length)).subs(z, 0) - M**2 * (1 + D))
    # Third row m3 = alpha m1 + beta m2: squared relation must be a perfect square.
    s, A, C = sp.symbols("s A C", positive=True)
    disc = sp.discriminant(sp.expand((A + s) * (C + s)), s)
    zero(disc - (A - C)**2)


def f05_wave():
    om = ell / z
    geo = Conformal(om)
    zero(geo.R + 12 / ell**2)
    k = sp.symbols("k", real=True)
    wave = sp.exp(sp.I * k * (x - t))
    psi = (z / ell)**2 * wave
    zero(flat_box(psi) - 2 / z**2 * psi)

    def tilde(f):
        return geo.box(f) - xi * geo.R * f - 2 / ell**2 * f

    zero(tilde(psi / om) - 2 * (6 * xi - 1) * z**3 / ell**5 * wave)
    # With another weight the same solution does map at xi = 0.
    for n in ((3 + sp.sqrt(17)) / 2, (3 - sp.sqrt(17)) / 2):
        other = (z / ell)**n * wave
        zero(sp.radsimp(sp.expand(tilde(other).subs(xi, 0) / other)))
    # Negative control: the stipulated weight (n = 3) fails at xi = 0.
    assert sp.simplify(tilde(psi / om).subs(xi, 0)) != 0
    # Quadratic profile: flat-frame operator has no xi dependence, image does.
    om = 1 + z**2 / ell**2
    geo = Conformal(om)
    q = flat_box(om) / om
    zero(q - 2 / (ell**2 + z**2))
    zero(geo.R + 6 * q / om**2)


if __name__ == "__main__":
    f01_operator()
    f02_f03_wave()
    f04_species()
    f05_wave()
    print("PASS R219 independent review: curvature, operator, weight, phase, current, species and F05 checks")
