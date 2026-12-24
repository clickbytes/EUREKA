"""R256 review: exact checks by the reviewer. Does not import the author's code."""
from itertools import combinations_with_replacement
from sympy import (Matrix, Rational as R, Function, symbols, eye, zeros, cos, sin, cosh, sqrt,
                   diff, simplify, expand, series, gamma, integrate, exp, oo, symbols)

# 1. Counts from characters. V = symmetric 2-tensors.
# No energy: dim End_G V = <chi(g)^2>. With energy: dim (Sym^2 V)^G = <(chi(g)^2 + chi(g^2))/2>.
def chi(g):
    return ((g.trace()) ** 2 + (g * g).trace()) / R(2)

def closure(gens):
    d = gens[0].rows
    seen = {eye(d).as_immutable()}
    front = list(seen)
    while front:
        new = []
        for a in front:
            for g in gens:
                p = (a * g).as_immutable()
                if p not in seen:
                    seen.add(p)
                    new.append(p)
        front = new
    return list(seen)

def finite_counts(group):
    n = R(len(group))
    free = sum(chi(g) ** 2 for g in group) / n
    ene = sum((chi(g) ** 2 + chi(g * g)) / 2 for g in group) / n
    return free, ene

C3 = Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
Z4 = Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 1]])
S4 = Matrix([[0, 1, 0], [-1, 0, 0], [0, 0, -1]])
Z2 = Matrix.diag(-1, -1, 1)
inv = -eye(3)
groups = {"T": ([Z2, C3], 12), "Th": ([Z2, C3, inv], 24), "O": ([Z4, C3], 24),
          "Td": ([S4, C3], 24), "Oh": ([Z4, C3, inv], 48)}
expected = {"T": (4, 3), "Th": (4, 3), "O": (3, 3), "Td": (3, 3), "Oh": (3, 3)}
for name, (gens, order) in groups.items():
    g = closure(gens)
    assert len(g) == order
    assert finite_counts(g) == expected[name], name
assert finite_counts([eye(3)]) == (36, 21)

z = symbols("z")

def const_term(p, shift=12):
    q = expand(p * z ** shift)
    return q.coeff(z, shift)

c1 = (z + 1 / z) / 2          # cos(theta)
c2 = (z ** 2 + z ** -2) / 2   # cos(2 theta)
c4 = (z ** 4 + z ** -4) / 2
# SO(3): class density (1 - cos theta) on the circle
tr1, tr2 = 1 + 2 * c1, 1 + 2 * c2
x = (tr1 ** 2 + tr2) / 2
x_of_square = (tr2 ** 2 + 1 + 2 * c4) / 2
haar = lambda f: const_term((1 - c1) * f)
assert haar(1) == 1
assert (haar(x ** 2), haar((x ** 2 + x_of_square) / 2)) == (2, 2)
# plane: rotations, then rotations and mirrors (a mirror has chi = 1, its square chi = 3)
p, p2 = 1 + 2 * c2, 1 + 2 * c4
so2 = (const_term(p ** 2), const_term((p ** 2 + p2) / 2))
assert so2 == (3, 2)
o2 = ((so2[0] + 1) / R(2), (so2[1] + R(1 + 3, 2)) / 2)
assert o2 == (2, 2)

# 2. Cauchy: a fully symmetric rank-4 tensor
assert len(list(combinations_with_replacement(range(3), 4))) == 15
assert [R(1, (d - 1) + 2) for d in (3, 2)] == [R(1, 4), R(1, 3)]

# 3. Class T without energy does net work when b != c
a, b, c = symbols("a b c")
Cn = Matrix([[a, b, c], [c, a, b], [b, c, a]])
anti = (Cn - Cn.T) / 2
assert anti != zeros(3) and anti.subs(c, b) == zeros(3)

# 4. Micro-rotation countermodel: a completion invariant under finite rotations
def rot(t):
    return Matrix([[cos(t), -sin(t)], [sin(t), cos(t)]])

F = Matrix(2, 2, symbols("f0:4"))
phi, q, al = symbols("phi q alpha")

def W_int(F_, ph):
    M = rot(ph).T * F_ - F_.T * rot(ph)
    return al / 8 * sum(m ** 2 for m in M)

assert simplify(W_int(rot(q) * F, phi + q) - W_int(F, phi)) == 0
e = symbols("e")
H = Matrix(2, 2, symbols("h0:4"))
lin = series(W_int(eye(2) + e * H, e * phi), e, 0, 3).removeO()
th = (H[1, 0] - H[0, 1]) / 2
assert simplify(lin - al * e ** 2 * (th - phi) ** 2) == 0

# explicit static solution with a non-symmetric stress and force balance
X = symbols("x")
mu, ga = symbols("mu gamma", positive=True)
al_p = symbols("alpha_p", positive=True)
ell = sqrt(ga * (2 * mu + al_p) / (4 * al_p * mu))
ph = cosh(X / ell)
theta = al_p * ph / (2 * mu + al_p)
P_yx = 2 * mu * theta + al_p * (theta - ph)
P_xy = 2 * mu * theta - al_p * (theta - ph)
assert simplify(P_yx) == 0                                   # d_x P_yx = 0
assert simplify(2 * al_p * (theta - ph) + ga * diff(ph, X, 2)) == 0
assert simplify(P_xy - P_yx) != 0                            # d_y P_xy = 0 holds, P not symmetric

# 5. Second gradient of the rotation: the couple-stress force stress has a symmetric equivalent
Y, beta = symbols("y beta")
u = Function("u")(X, Y)
v = Function("v")(X, Y)
lap = lambda f: diff(f, X, 2) + diff(f, Y, 2)
om = (diff(v, X) - diff(u, Y)) / 2
anti_s = Matrix([[0, beta * lap(om)], [-beta * lap(om), 0]])
eps = Matrix([[diff(u, X), (diff(u, Y) + diff(v, X)) / 2], [(diff(u, Y) + diff(v, X)) / 2, diff(v, Y)]])
dv = diff(u, X) + diff(v, Y)
tau = (-beta * (eps - dv * eye(2))).applyfunc(lap)
div = lambda s: Matrix([diff(s[0, 0], X) + diff(s[0, 1], Y), diff(s[1, 0], X) + diff(s[1, 1], Y)])
assert anti_s != zeros(2) and tau == tau.T
assert (div(tau) - div(anti_s)).applyfunc(lambda f: simplify(f.doit())) == zeros(2, 1)

# every second derivative of u is a combination of strain gradients
xs = symbols("x0:3")
us = [Function(f"w{i}")(*xs) for i in range(3)]
E = lambda i, j: (diff(us[i], xs[j]) + diff(us[j], xs[i])) / 2
for i in range(3):
    for j in range(3):
        for k in range(3):
            rhs = diff(E(i, j), xs[k]) + diff(E(i, k), xs[j]) - diff(E(j, k), xs[i])
            assert simplify(diff(us[i], xs[j], xs[k]) - rhs) == 0

# 6. The stated premises without SMB do not give a small state for a small load
y = symbols("y")
W = y ** 2 * (1 - y) ** 2
S = diff(W, y)
assert S.subs(y, 0) == 0 and diff(S, y).subs(y, 0) == 2
assert S.subs(y, 1) == 0 and diff(S, y).subs(y, 1) == 2       # a second stable state at zero load
# Maxwell at a fixed time is still proportional to the load
s, t, Em, eta = symbols("s t E eta", positive=True)
assert diff(s * (1 / Em + t / eta), s, 2) == 0

# 7. Boltzmann quartic, Langevin, string
kap, kT, r = symbols("kappa kT r", positive=True)
w = exp(-kap * r ** 4 / (4 * kT))
ratio = integrate(r ** 2 * w, (r, 0, oo)) / integrate(w, (r, 0, oo)) / kT
assert simplify(ratio / (2 * gamma(R(3, 4)) / gamma(R(1, 4)) / sqrt(kap * kT))) == 1
k, L, a_ = symbols("k L a", positive=True)
assert simplify(diff(k * (sqrt(a_ ** 2 + r ** 2) - L) ** 2, r, 2).subs(r, 0) - 2 * k * (a_ - L) / a_) == 0

# 8. Bounds: uniaxial pull solved as a d x d problem
lam, m = symbols("lam m")
for d in (2, 3):
    C = Matrix(d, d, lambda i, j: lam + (2 * m if i == j else 0))
    strain = C.inv() * Matrix([1] + [0] * (d - 1))
    nu = simplify(-strain[1] / strain[0])
    assert simplify(nu - lam / ((d - 1) * lam + 2 * m)) == 0
assert R(-3, 4) + 2 > 0 and R(-3, 4) + R(2, 3) < 0

# 9. Measured constants as quoted by the source
C11, C12, C44 = R("297.0"), R("95.2"), R("155.7")
assert C12 - C44 == R("-60.5") and (C12 - C44) ** 2 > 25 * (R("0.7") ** 2 + R("0.5") ** 2)

# 10. Second round. The gradient energy beta|grad theta|^2 is a strain-gradient energy,
# so the literal conjugate of grad u (at fixed higher gradients) is symmetric.
ex = lambda i, j, k: diff(eps[i, j], (X, Y)[k])
assert simplify(diff(om, X) - (ex(0, 1, 0) - ex(0, 0, 1))) == 0
assert simplify(diff(om, Y) - (ex(1, 1, 0) - ex(0, 1, 1))) == 0
g = symbols("g0:4")
l_, m2_ = symbols("l_ m_")
G = Matrix(2, 2, g)
Es_ = (G + G.T) / 2
W0 = m2_ * sum(v_ ** 2 for v_ in Es_) + l_ / 2 * Es_.trace() ** 2
conj = Matrix(2, 2, lambda i, j: diff(W0, G[i, j]))   # the gradient term does not depend on G
assert conj == conj.T

# 11. Central forces under pressure: bonds spread uniformly in three dimensions.
# <n_i n_j n_k n_l> = (dd + dd + dd)/15, so C is isotropic with lambda = mu = c.
th_, ph_ = symbols("th ph")
from sympy import pi
def avg(f):
    return integrate(integrate(f * sin(th_), (th_, 0, pi)), (ph_, 0, 2 * pi)) / (4 * pi)
n1, n2, n3 = sin(th_) * cos(ph_), sin(th_) * sin(ph_), cos(th_)
assert simplify(avg(n3 ** 4) - R(1, 5)) == 0
assert simplify(avg(n1 ** 2 * n3 ** 2) - R(1, 15)) == 0
cc, pr = symbols("c p")
E3 = Matrix(3, 3, symbols("a0:9"))
E3 = (E3 + E3.T) / 2
stress = cc * E3.trace() * eye(3) + 2 * cc * E3 - pr * (2 * E3 - E3.trace() * eye(3))
lam_eff, mu_eff = cc + pr, cc - pr
assert (stress - lam_eff * E3.trace() * eye(3) - 2 * mu_eff * E3).expand() == zeros(3)
assert lam_eff - mu_eff == 2 * pr

# 12. Flat sheet: strain scales as s^2 under (u, w) -> (s^2 u, s w); load = 4 E(1) delta^3
sc, E1, dl = symbols("s E1 delta", positive=True)
wf = Function("wf")(X, Y)
strain = lambda a1, a2, b: Matrix(2, 2, lambda i, j: (diff((a1, a2)[i], (X, Y)[j])
                                  + diff((a1, a2)[j], (X, Y)[i])) / 2 + diff(b, (X, Y)[i]) * diff(b, (X, Y)[j]) / 2)
assert (strain(sc ** 2 * u, sc ** 2 * v, sc * wf) - sc ** 2 * strain(u, v, wf)).expand() == zeros(2)
assert diff(E1 * dl ** 4, dl) == 4 * E1 * dl ** 3

# 13. "The linear range closes as T -> 0" is not general: a harmonic spring is linear at all f and T
kh, f_ = symbols("k_h f", positive=True)
xx = symbols("xx", real=True)
weight = exp(-(kh * (xx - f_ / kh) ** 2) / (2 * kT))
mean = integrate(xx * weight, (xx, -oo, oo)) / integrate(weight, (xx, -oo, oo))
assert simplify(mean - f_ / kh) == 0

# 14. Small H does not make grad H small: u = d^3 sin(x/d^2)
dd = symbols("d", positive=True)
ud = dd ** 3 * sin(X / dd ** 2)
assert simplify(diff(ud, X) - dd * cos(X / dd ** 2)) == 0
assert simplify(diff(ud, X, 2) + sin(X / dd ** 2) / dd) == 0

print("PASS R256 review")
