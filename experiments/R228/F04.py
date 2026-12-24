"""R228/F04: compensator Weyl invariance, frozen sectors, clock ratios."""
import sympy as sp

t, z = sp.symbols("t z")

# 1. Conformally flat metric g = O^2 eta, O(t,z). sqrt(-g) = O^4, R = -6 box_eta(O) / O^3.
O = sp.Function("O")(t, z)
chi = sp.Function("chi")(t, z)
box = lambda f: -f.diff(t, 2) + f.diff(z, 2)
grad = lambda f, g: -f.diff(t) * g.diff(t) + f.diff(z) * g.diff(z)


def lagrangian(O_, chi_, kinetic=1):
    R = -6 * box(O_) / O_**3
    return O_**4 * chi_**2 * R / 12 + kinetic * O_**2 * grad(chi_, chi_) / 2


# total derivative d_mu( -O chi^2 d^mu O / 2 )
divergence = -(-(O * chi**2 * O.diff(t)).diff(t) + (O * chi**2 * O.diff(z)).diff(z)) / 2
only_product = grad(O * chi, O * chi) / 2
assert sp.simplify(lagrangian(O, chi) - divergence - only_product) == 0   # depends on O*chi only
assert sp.simplify(lagrangian(O, chi, 0) - divergence - only_product) != 0   # control
# R formula against the FRW value R = 6 a''/a^3
a = sp.Function("a")(t)
assert sp.simplify(-6 * box(a) / a**3 - 6 * a.diff(t, 2) / a**3) == 0

# 2. Gauge chi^2 = 6 M^2 turns chi^2 R/12 - lam chi^4/4 into (M^2/2)(R - 2 Lambda), Lambda = 9 lam M^2
M, lam, R = sp.symbols("M lambda R")
c2 = 6 * M**2
assert sp.expand(c2 * R / 12 - lam * c2**2 / 4 - M**2 / 2 * (R - 2 * 9 * lam * M**2)) == 0

# 3. A common variation of v and Lambda_QCD leaves clock ratios fixed while v/M_Pl varies
s = sp.Function("s")(t)
a1, b1, a2, b2, L0, v0, MP = sp.symbols("a1 b1 a2 b2 Lambda0 v0 M_Pl", positive=True)
ratio = (a1 * L0 * s + b1 * v0 * s) / (a2 * L0 * s + b2 * v0 * s)
assert sp.simplify(ratio.diff(t)) == 0 and sp.diff(v0 * s / MP, t) != 0

# 3b. Two-scalar model: trace of the metric equation plus phi times the phi equation
w, nu, ph, Rc, T, dph, dch, bx = sp.symbols("omega nu phi R T dphi2 dchi2 box")
trace = -ph * Rc - (8 * sp.pi * T - w * dph / ph - nu * ph * dch - 3 * bx)
phi_eq = Rc + 2 * w * bx / ph - w * dph / ph**2 - nu * dch
assert sp.expand(trace + ph * phi_eq - ((3 + 2 * w) * bx - 8 * sp.pi * T)) == 0

# 3c. Two dust species: only V' + sum n_i0 m_i' / a^3 = 0 is forced
n1, n2, m1p, m2p, V1 = sp.symbols("n1 n2 m1p m2p V1")
two = V1 + (n1 * m1p + n2 * m2p) / a**3
assert two.subs({V1: 0, n1: 1, n2: 1, m1p: 1, m2p: -1}) == 0

# 4. phi = const with dust of mass m(phi): V'(phi0) + n(t) m'(phi0) = 0 with n = n0 / a^3
Vp, mp, n0 = sp.symbols("Vprime mprime n0")
cond = Vp + n0 / a**3 * mp
assert sp.simplify(cond.diff(t) + 3 * a.diff(t) / a * n0 / a**3 * mp) == 0
assert sp.solve([cond.subs(a, 1), cond.subs(a, 2)], [Vp, mp * 1], dict=True)[0] == {Vp: 0, mp: 0}
# a model that does have an exact frozen sector: m = m0(1 + g phi^2), V = mu^2 phi^2 / 2 at phi = 0
phi, g, m0, mu, n = sp.symbols("phi g m0 mu n")
source = sp.diff(mu**2 * phi**2 / 2 + n * m0 * (1 + g * phi**2), phi)
assert source.subs(phi, 0) == 0
# and one that does not: linear coupling
assert sp.diff(mu**2 * phi**2 / 2 + n * m0 * (1 + g * phi), phi).subs(phi, 0) != 0
print("PASS F04")
