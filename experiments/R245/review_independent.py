"""Independent checks for the R245 review. Imports nothing from the author's files."""
import sympy as sp

t, x, y, z = sp.symbols("t x y z")
X = [x, y, z]


def Z(e):
    assert sp.simplify(e) == 0, sp.simplify(e)


def einstein(g, q):
    n, gi = len(q), g.inv()
    C = [[[sp.simplify(sum(gi[a, d] * (g[d, b].diff(q[c]) + g[d, c].diff(q[b]) - g[b, c].diff(q[d]))
          for d in range(n)) / 2) for c in range(n)] for b in range(n)] for a in range(n)]
    Ric = sp.Matrix(n, n, lambda b, d: sum(
        C[a][b][d].diff(q[a]) - C[a][b][a].diff(q[d])
        + sum(C[a][a][e] * C[e][b][d] - C[a][d][e] * C[e][b][a] for e in range(n)) for a in range(n)))
    R = sum(gi[i, j] * Ric[i, j] for i in range(n) for j in range(n))
    return sp.simplify(Ric - g * R / 2)


# F01: with rotations only, d = 2 admits spin (negative control for the premise as worded).
H, om, c, s = sp.Rational(1), sp.Rational(1), sp.Rational(3, 5), sp.Rational(4, 5)
A, R2 = sp.Matrix([[H, -om], [om, H]]), sp.Matrix([[c, -s], [s, c]])
assert A * R2 == R2 * A and A != H * sp.eye(2)

# F02: screened gravity HAS isotropic flows with a'' != 0 once density is not assumed uniform.
a = sp.Function("a")(t)
G, mu, C, r0 = sp.symbols("G mu C r0", positive=True)
Hh, q = a.diff(t) / a, C / a**5                      # q = a''/a
r2 = x*x + y*y + z*z
rho = r0 / a**3 + mu**2 * q * r2 / (8 * sp.pi * G)
Phi = -(4 * sp.pi * G * rho + 3 * q) / mu**2
Z(sum(Phi.diff(v, 2) for v in X) - mu**2 * Phi - 4 * sp.pi * G * rho)
for v in X:
    Z(-Phi.diff(v) - q * v)                           # g = (a''/a) x
Z(rho.diff(t) + sum(Hh * v * rho.diff(v) for v in X) + 3 * Hh * rho)

# F02: static Plummer sphere. IEO (v = 0), Gauss law, mass conservation; pressure not uniform.
r, M, b = sp.symbols("r M b", positive=True)
Pl = -G * M / sp.sqrt(r*r + b*b)
rp = 3 * M * b*b / (4 * sp.pi * (r*r + b*b)**sp.Rational(5, 2))
pp = G * M*M * b*b / (8 * sp.pi * (r*r + b*b)**3)
Z((r*r * Pl.diff(r)).diff(r) / r**2 - 4 * sp.pi * G * rp)
Z(pp.diff(r) + rp * Pl.diff(r))
assert pp.diff(r) != 0

# F02: D = 4 keeps the form H^2 = const*rho - kappa/a^2; D = 2 does not.
k = sp.symbols("k", positive=True)                    # a'' = -k a^(1-D)
I4 = a.diff(t)**2 - k / a**2
Z(I4.diff(t).subs(a.diff(t, 2), -k / a**3))           # H^2 = k rho/rho0 - kappa/a^2, rho = rho0/a^4

# F04 Palatini: own derivation of the 00 equation in the metric h = F g.
F = sp.Function("F")(t)
h = sp.diag(-F, F*a*a, F*a*a, F*a*a)
Z(einstein(h, [t, x, y, z])[0, 0] - 3 * (Hh + F.diff(t) / (2*F))**2)
al, T = sp.symbols("alpha T")                          # kappa*T = T
R = -T
f, fp = R + al*R*R, 1 + 2*al*R
Z(fp*R - 2*f - T)
# Uniform constant T: all derivative terms vanish, yet G is not kappa*T.
extra = -(R*fp - f) / (2*fp)
Z(extra + al*T*T / (2*(1 - 2*al*T)))
assert extra != 0 and sp.simplify(T/fp - T) != 0

# Matching: G_nn of the surface is the interior G^r_r. It already contains the dust equation.
K, th, ph = sp.symbols("K theta phi")
g = sp.diag(-1, a*a/(1 - K*r*r), a*a*r*r, a*a*r*r*sp.sin(th)**2)
Grr = sp.simplify(einstein(g, [t, r, th, ph])[1, 1] / g[1, 1])
Z(Grr + (a * (a.diff(t)**2 + K)).diff(t) / (a*a * a.diff(t)))

# Without JUN: a = t, rho = 3M/(4 pi a^3 r^3) keeps vacuum exterior and mass rule, breaks the law.
rh = 3*M / (4*sp.pi * t**3)                           # comoving radius 1
assert sp.simplify(1/t**2 - 8*sp.pi*G*rh/3) != 0

# F05: domain acceleration against mean of the local accelerations.
f1 = sp.Rational(1, 2)
q1, q2, h1, h2 = sp.Rational(2, 9), sp.Rational(1, 9), sp.Rational(2, 3), 0
mean = -f1*q1 - (1-f1)*q2
assert mean == -sp.Rational(1, 6)
assert mean + 2*f1*(1-f1)*(h1-h2)**2 == sp.Rational(1, 18)
# One closed region alone already has H^2 != 8 pi G rho/3.
assert h2**2 != 2*q2

# F05 BBN: without pressure source, the first integral needs rho*a^4 constant.
Aa = sp.Function("A")(t)                               # A = rho a^4
rr = Aa / a**4
res = (a.diff(t)**2 - 4*sp.pi*G*rr*a*a/3).diff(t).subs(a.diff(t, 2), -4*sp.pi*G*rr*a/3)
Z(res + 4*sp.pi*G*Aa.diff(t) / (3*a*a))
S2 = 1 + sp.Rational(7, 43) * sp.Rational(-111, 1000)
assert round(float(S2), 3) == 0.982
# Second round: dimensions. a''/a is linear in rho in every D; the affine H^2 fails only at D = 2.
n, Om, r0 = sp.symbols("D Omega rho0", positive=True)
A = sp.symbols("A", positive=True)                     # scale factor as variable
acc = -Om * G * r0 * A**(1 - n) / n
first = 2 * Om * G * r0 * A**(2 - n) / (n * (n - 2))  # adot^2 + kappa, D != 2
Z(first.diff(A) - 2 * acc)
Z((-Om * G * r0 * sp.log(A)).diff(A) - 2 * acc.subs(n, 2))
Z((first / A**2).subs(n, 1) + 2 * Om * G * r0 / A**3 * A**2)   # D = 1: affine, sign reversed

# Second round: same rho_D, two accelerations. So no function of rho_D gives a_D''/a_D.
rho_bar = f1*q1 + (1-f1)*q2                            # 4 pi G rho_D / 3
assert -rho_bar == -sp.Rational(1, 6) != sp.Rational(1, 18)

# Second round: Newtonian dust is already linear in rho (short answer).
assert (-4 * sp.pi * G * r / 3).diff(r, 2) == 0
print("PASS R245 review")
