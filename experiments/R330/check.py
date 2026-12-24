"""R330: exact checks for light in a box. Units c=1 unless c is written."""
import sympy as sp

R, p, Mw, A, s, k, m1, m2, q1, q2, x1, x2, L, c, v, a, x, M, r, Lam = sp.symbols(
    "R p Mw A s k m1 m2 q1 q2 x1 x2 L c v a x M r Lambda", positive=True)

# 1. spherical shell holding traceless gas (F01)
V = sp.Rational(4, 3) * sp.pi * R**3
E_gas = 3 * p * V
tension = p * R / 2                       # Laplace law
int_trace_stress_wall = -2 * tension * 4 * sp.pi * R**2
assert sp.simplify(int_trace_stress_wall + E_gas) == 0
assert sp.simplify((Mw - int_trace_stress_wall) - (Mw + E_gas)) == 0

# 2. moving box: two walls (or wall and light, m=0) joined by a tension k, x2 > x1
E1, E2 = sp.sqrt(m1**2 + q1**2), sp.sqrt(m2**2 + q2**2)
D = x2 - x1
v1, v2, f1, f2 = q1 / E1, q2 / E2, k, -k
M_tot = E1 + E2 + k * D
dM = v1 * f1 + v2 * f2 + k * (v2 - v1)
assert sp.simplify(dM) == 0
minus_T = m1**2 / E1 + m2**2 / E2 + 2 * k * D     # string: rho = k, T_xx = -k
dG = v1 * q1 + x1 * f1 + v2 * q2 + x2 * f2       # d/dt (x1 q1 + x2 q2)
assert sp.simplify(M_tot - minus_T - dG) == 0
# negative control: forget the string stress and the identity fails
assert sp.simplify(M_tot - (minus_T - k * D) - dG) != 0

# 3. light clock (F02)
g = 1 / sp.sqrt(1 - v**2 / c**2)
T_long = (L / g) / (c - v) + (L / g) / (c + v)
assert sp.simplify(T_long - g * 2 * L / c) == 0
T_rind = 2 * sp.integrate(1 / (c * (1 + a * x / c**2)), (x, 0, L))
assert sp.simplify(sp.series(T_rind, a, 0, 2).removeO() - (2 * L / c - a * L**2 / c**3)) == 0

# 4. wall size: shell with surface energy s and light A/R
M_R = 4 * sp.pi * s * R**2 + A / R
R0 = (A / (8 * sp.pi * s))**sp.Rational(1, 3)
assert sp.simplify(sp.diff(M_R, R).subs(R, R0)) == 0
assert sp.solve(sp.diff(M_R.subs(s, 0), R), R) == []

# 5. static closed universe with radiation and Lambda (kappa rho = Lambda)
y = sp.symbols("y", positive=True)        # scale factor
C = Lam * (sp.sqrt(3 / (2 * Lam)))**4 / 3
acc = -C / y**3 + Lam * y / 3
a0 = sp.sqrt(3 / (2 * Lam))
assert sp.simplify(acc.subs(y, a0)) == 0
w2 = sp.simplify(sp.diff(acc, y).subs(y, a0))
assert sp.simplify(w2 - 4 * Lam / 3) == 0
period = 2 * sp.pi * a0 / 2               # lowest Maxwell mode, omega = 2/a0
assert sp.simplify((1 / sp.sqrt(w2)) / period - 1 / (sp.pi * sp.sqrt(2))) == 0

# 6. photon ring of Schwarzschild
f = 1 - 2 * M / r
rdot2 = f**2 * (1 - 27 * M**2 * f / r**2)
lam = sp.sqrt(sp.simplify(sp.diff(rdot2, r, 2).subs(r, 3 * M) / 2))
orbit = 2 * sp.pi * 3 * M / sp.sqrt(sp.Rational(1, 3))
assert sp.simplify(rdot2.subs(r, 3 * M)) == 0
assert sp.simplify(lam * orbit - 2 * sp.pi) == 0

# 7. same trace integral, different count; same count, different trace integral
tau, L1, L2, M1, M2 = sp.symbols("tau L1 L2 M1 M2", positive=True)
ratio = lambda Mb, Lb: (tau / (2 * Lb)) / (Mb * tau)
assert sp.simplify(ratio(M1, L1) - ratio(M1, L2)) != 0
assert sp.simplify(ratio(M1, L1) - ratio(M2, L1)) != 0

# 8. many wave periods per e-fold (S^3 mode n; light-ring mode l)
n, l = sp.symbols("n l", positive=True)
per_S3 = (1 / sp.sqrt(w2)) / (2 * sp.pi * a0 / n)
assert sp.simplify(per_S3 - n / (2 * sp.sqrt(2) * sp.pi)) == 0
omega, gamma = (l + sp.Rational(1, 2)) * lam, lam / 2     # eikonal formula, assumed
assert sp.simplify(omega / (2 * sp.pi * gamma) - (l + sp.Rational(1, 2)) / sp.pi) == 0

# 9. spreading packet: monotone count with I = E (t - t0)^2 + Imin
En, Imin, dt = sp.symbols("E Imin dt", positive=True)
N = sp.sqrt((En * dt**2 + Imin) / Imin - 1)
assert sp.simplify(N - dt / sp.sqrt(Imin / En)) == 0
# 10. sigma shell at equilibrium
assert sp.simplify(M_R.subs(A, 8 * sp.pi * s * R**3) - 12 * sp.pi * s * R**2) == 0

print("PASS R330")
