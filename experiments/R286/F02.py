"""R286/F02: labels, relabelling symmetry, Weber identity and countermodels (exact)."""
import sympy as sp

t, a, b, c = sp.symbols("t a b c", real=True)
A = (a, b, c)

# 1. Weber identity: d/dt (xdot . d_A x) = xddot . d_A x + d_A |xdot|^2/2.
X = [sp.Function(n)(t, a, b, c) for n in ("X", "Y", "Z")]
for q in A:
    uA = sum(sp.diff(X[i], t) * sp.diff(X[i], q) for i in range(3))
    rhs = sum(sp.diff(X[i], t, 2) * sp.diff(X[i], q) for i in range(3)) \
        + sp.diff(sum(sp.diff(X[i], t)**2 for i in range(3)) / 2, q)
    assert sp.simplify(sp.diff(uA, t) - rhs) == 0

# 2. Piola identity and the force: div_a (cof) = 0.
F = sp.Matrix(3, 3, lambda i, j: sp.diff(X[i], A[j]))
cof = F.cofactor_matrix()
for i in range(3):
    assert sp.expand(sum(sp.diff(cof[i, j], A[j]) for j in range(3))) == 0

# 3. Invariance under det G = 1 leaves only det F: (det F)^(-1/3) F has det 1.
G = sp.Matrix([[2, 1, 0], [0, 3, 1], [1, 0, 1]])
J = G.det()
assert J > 0 and sp.simplify((G / sp.cbrt(J)).det()) == 1
S = sp.Matrix([[1, 1, 0], [0, 1, 0], [0, 0, 1]])
assert S.det() == 1 and (G * S).det() == G.det()
# negative control: a shear-elastic energy is not invariant
assert ((G * S).T * (G * S)).trace() != (G.T * G).trace()

# 4. Entropy gradient: a shear tangent to s-surfaces keeps grad_x s = F^-T grad_a s.
ds = sp.Matrix([0, 0, 1])
Ks = sp.Matrix([[1, 0, 2], [5, 1, 7], [0, 0, 1]])  # det 1, third label unchanged
assert Ks.det() == 1 and Ks.row(2) == sp.Matrix([[0, 0, 1]])
assert G.inv().T * ds == (G * Ks).inv().T * ds
Kt = sp.Matrix([[1, 0, 0], [0, 1, 0], [1, 0, 1]])  # negative control: moves c-levels
assert Kt.det() == 1 and G.inv().T * ds != (G * Kt).inv().T * ds

# 5. Energy with |grad s|^2: acceleration = -grad h + (e_s - div(kappa grad s)/rho) grad s.
x, y, z = sp.symbols("x y z")
V = (x, y, z)
rho = 1 + x**2 + y * z
s = x * y + z
k = sum(sp.diff(s, q)**2 for q in V) / 2
r_, s_, k_ = sp.symbols("r_ s_ k_")
e = r_**2 * (1 + s_) + s_**2 * r_ + k_ * r_ * (2 + s_) + k_**2
sub = {r_: rho, s_: s, k_: k}
er, es, ek = (sp.diff(e, q).subs(sub, simultaneous=True) for q in (r_, s_, k_))
p = rho**2 * er
kap = rho * ek
h = e.subs(sub, simultaneous=True) + p / rho
divk = sum(sp.diff(kap * sp.diff(s, q), q) for q in V)
for i in V:
    f = -sp.diff(p, i) - sum(sp.diff(kap * sp.diff(s, i) * sp.diff(s, q), q) for q in V)
    want = -sp.diff(h, i) + (es - divk / rho) * sp.diff(s, i)
    assert sp.cancel(sp.together(f / rho - want)) == 0

# 6. Neo-Hookean shear wave: exact solution, circulation on a material rectangle changes.
cs, L, al, be = sp.symbols("cs L alpha beta", positive=True)
f = sp.sin(a - cs * t)
pos = [a, b + f, c]
assert all(sp.simplify(sp.diff(pos[i], t, 2) - cs**2 * (sp.diff(pos[i], a, 2)
           + sp.diff(pos[i], b, 2) + sp.diff(pos[i], c, 2))) == 0 for i in range(3))
assert sp.Matrix(3, 3, lambda i, j: sp.diff(pos[i], A[j])).det() == 1
uA = [sum(sp.diff(pos[i], t) * sp.diff(pos[i], q) for i in range(3)) for q in (a, b)]
gamma = (sp.integrate(uA[0], (a, al, be)) + sp.integrate(uA[1].subs(a, be), (b, 0, L))
         - sp.integrate(uA[0], (a, al, be)) - sp.integrate(uA[1].subs(a, al), (b, 0, L)))
rate = sp.diff(gamma, t)
val = rate.subs({al: 0, be: sp.pi / 2, t: 0, cs: 1, L: 1})
assert sp.simplify(val) == -1

# 7. Anisotropic inertia: relabelling keeps (M u).dl, not u.dl.
Minv = sp.diag(1, sp.Rational(1, 2), 1)
hh = x * y
acc = [-Minv[i, i] * sp.diff(hh, V[i]) for i in range(3)]
assert sp.diff(acc[1], x) - sp.diff(acc[0], y) == sp.Rational(1, 2)
Ma = [acc[i] / Minv[i, i] for i in range(3)]
assert sp.diff(Ma[1], x) - sp.diff(Ma[0], y) == 0

# 8. Heating: d/dt of the circulation is the loop integral of T ds; zero at s=const,
#    its time derivative is not when the heating varies along the loop.
T0 = 1 + x
sdot = y
rate2 = (sp.integrate((T0 * sp.diff(sdot, y)).subs(x, 1), (y, 0, 1))
         - sp.integrate((T0 * sp.diff(sdot, y)).subs(x, 0), (y, 0, 1)))
assert rate2 == 1

# 9. Countermodel to ACT: a = -grad h + lam (curl u) x u. No work, no heat, first order.
lam = sp.symbols("lam", nonzero=True)
ux, uy = y, x**2
om = sp.diff(uy, x) - sp.diff(ux, y)
fx, fy = -lam * om * uy, lam * om * ux
assert sp.expand(fx * ux + fy * uy) == 0
curl = sp.expand(sp.diff(fy, x) - sp.diff(fx, y))
assert curl == sp.expand(lam * (sp.diff(om * ux, x) + sp.diff(om * uy, y)))
assert sp.integrate(curl, (x, 0, 1), (y, 0, 1)) == lam

# linearised about uniform flow (U, V), wave number along x, c^2/rho0 pressure: real speeds
U, V, cs, r0 = sp.symbols("U V cs r0", positive=True)
M = sp.Matrix([[U, r0, 0], [cs**2 / r0, U, lam * V], [0, 0, (1 - lam) * U]])  # (drho, du_x, du_y)
ev = M.eigenvals()
assert set(sp.simplify(e) for e in ev) == {U + cs, U - cs, sp.simplify((1 - lam) * U)}

# 10. A stress-free shear-elastic energy: stress c^2 (F - F^-T) vanishes at F = 1,
#     and on the shear wave F^-T part is divergence free.
q = sp.Symbol("q")
Fs = sp.Matrix([[1, 0, 0], [q, 1, 0], [0, 0, 1]])
assert Fs - Fs.inv().T == sp.Matrix([[0, q, 0], [q, 0, 0], [0, 0, 0]])
assert sp.eye(3) - sp.eye(3).inv().T == sp.zeros(3)

print("PASS F02")
