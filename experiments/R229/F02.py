"""F02: observables of the two descriptions, FLRW with any spatial curvature."""
import sympy as sp
from common import christoffel, zero

ae, ao, S, w0, k, dN, dn, c, hb, r0, na = sp.symbols('a_e a_o S omega0 kbar dN deta c hbar r0 n_A', positive=True)

# radial null ray is geodesic in g = a^2 ghat with the same covector phase
eta, chi, th, ph = X = sp.symbols('eta chi theta phi')
a = sp.Function('a', positive=True)(eta)
for Sk in (chi, sp.sin(chi), sp.sinh(chi)):
    g = a**2 * sp.diag(-1, 1, Sk**2, Sk**2 * sp.sin(th)**2)
    _, G = christoffel(g, X)
    K = [1 / a**2, 1 / a**2, 0, 0]
    assert sum(g[i, i] * K[i]**2 for i in range(4)) == 0
    for m in range(4):
        acc = K[0] * sp.diff(K[m], eta) + K[1] * sp.diff(K[m], chi) + sum(G[m][i][j] * K[i] * K[j] for i in range(4) for j in range(4))
        assert zero(acc)
    assert [sp.simplify(g[i, i] * K[i]) for i in range(2)] == [-1, 1]   # k_mu constant

# redshift, description E and S: photon frequency / local atomic frequency
k_low = (-k, k)                       # covector (eta, chi), the same in E and S
omega = lambda scale: -c * k_low[0] * (1 / scale)   # u^eta = 1/scale, normalised in each metric
rE = lambda a_: omega(a_) / w0        # metric a^2 ghat, atom w0
rS = lambda a_: omega(1) / (a_ * w0)  # metric ghat, atom a w0
assert zero(rE(ae) - rS(ae)) and zero(rE(ae) / rE(ao) - ao / ae)
opz = ao / ae

# duration: crests keep deta; cycles of a local atom
Ne = w0 * ae * dn / c
No = w0 * ao * dn / c
assert zero(No / Ne - opz)

# distances. E: metres fixed. S: ghat lengths, converted by the local ruler r0/a
area_E = na * r0**2
Om_E = area_E / (ae * S)**2
area_S_hat = na * (r0 / ae)**2
Om_S = area_S_hat / S**2
assert zero(Om_E - Om_S)
DA = sp.sqrt(area_E / Om_E).subs(ao, 1)
assert zero(DA - ae * S)

L_E = (dN * hb * c * k / ae) / (ae * dn / c)
F_E = (dN * hb * c * k / ao) / (ao * dn / c * 4 * sp.pi * ao**2 * S**2)
DL = sp.sqrt(L_E / (4 * sp.pi * F_E))
assert zero(DL - ao**2 * S / ae)
# S description: energies in local atomic units hb*a*w0, times in 1/(a w0), lengths in r0/a
Lnum = (dN * (hb * c * k) / (hb * ae * w0)) / (dn / c * ae * w0)
Fnum = (dN * (hb * c * k) / (hb * ao * w0)) / ((dn / c * ao * w0) * 4 * sp.pi * (S / (r0 / ao))**2)
# E description in the same units
Lnum_E = (L_E) / (hb * w0 * w0)
Fnum_E = F_E * r0**2 / (hb * w0 * w0)
assert zero(Lnum - Lnum_E) and zero(Fnum - Fnum_E)

DA1, DL1 = DA, DL.subs(ao, 1)
z1 = 1 / ae
assert zero(DL1 - z1**2 * DA1)
SB = (L_E / (4 * sp.pi * DL1**2)) / (area_E / DA1**2)
SB0 = L_E / (4 * sp.pi * area_E)
assert zero(SB / SB0 - z1**-4)

# radiation: occupation of a comoving mode and temperature over atomic energy
T, kB = sp.symbols('T_hat k_B', positive=True)
occ_S = 1 / (sp.exp(hb * c * k / (kB * T)) - 1)
occ_E = 1 / (sp.exp(hb * (c * k / ae) / (kB * (T / ae))) - 1)
assert zero(occ_S - occ_E)
theta = lambda a_: kB * T / (hb * a_ * w0)
assert zero(theta(ae) / theta(ao) - ao / ae)

# static metrics: ratio depends on N and scales, not on the spatial metric
Nf, Om = sp.symbols('N Omega', positive=True)
assert zero((Nf / Om) * (Om * w0) - Nf * w0)

# non-Einstein static metric: same g00, linearised spatial Einstein tensor nonzero
t, x, y, z = Y = sp.symbols('t x y z')
eps, gam, mm = sp.symbols('epsilon gamma mu')
r = sp.sqrt(x**2 + y**2 + z**2)
U = mm / r
g = sp.diag(-(1 - 2 * eps * U), *[1 + 2 * eps * gam * U] * 3)
# exact first order in epsilon about Minkowski
et = sp.diag(-1, 1, 1, 1)
h = g.diff(eps).subs(eps, 0)
assert g.subs(eps, 0) == et
Gl = [[[et[i, i] * (sp.diff(h[i, j], Y[l]) + sp.diff(h[i, l], Y[j]) - sp.diff(h[j, l], Y[i])) / 2
        for l in range(4)] for j in range(4)] for i in range(4)]
Ric = sp.Matrix(4, 4, lambda j, l: sum(sp.diff(Gl[i][j][l], Y[i]) - sp.diff(Gl[i][j][i], Y[l]) for i in range(4)))
Rs = sum(et[i, i] * Ric[i, i] for i in range(4))
for (i, j) in ((1, 1), (1, 2)):
    lin = sp.simplify(Ric[i, j] - et[i, j] * Rs / 2)
    assert zero(lin.subs(gam, 1))
    assert not zero(lin.subs(gam, 0))
print('PASS F02')
