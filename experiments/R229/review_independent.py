"""Independent checks for the R229 review. Signature (-+++)."""
import sympy as sp

t = sp.symbols('t', real=True)
x = sp.symbols('x0:4', real=True)


def ricci_scalar(g, X):
    gi = g.inv()
    n = 4
    G = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
               for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    Ric = sp.zeros(n)
    for b in range(n):
        for c in range(n):
            Ric[b, c] = sp.simplify(sum(
                sp.diff(G[a][b][c], X[a]) - sp.diff(G[a][b][a], X[c])
                + sum(G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a] for d in range(n))
                for a in range(n)))
    return Ric, sp.simplify(sum(gi[i, i] * Ric[i, i] for i in range(n))), G


def zero(e):
    return sp.simplify(e) == 0


X = (t,) + x[1:]
# 1. Gravity identity on an anisotropic base with time-dependent Omega.
b = [sp.Function('b%d' % i, positive=True)(t) for i in range(3)]
Om = sp.Function('O', positive=True)(t)
mu = sp.symbols('mu', positive=True)
gh = sp.diag(-1, *[q**2 for q in b])
V = b[0] * b[1] * b[2]
_, Rh, _ = ricci_scalar(gh, X)
_, R, _ = ricci_scalar(Om**2 * gh, X)
lhs = Om**4 * V * mu**2 * R / 2
rhs = V * ((mu * Om)**2 * Rh / 2 - 3 * mu**2 * sp.diff(Om, t)**2)   # ghat^tt = -1
# divergence -3 mu^2 d_i(sqrt(-gh) ghat^ij Om d_j Om)
bdy = 3 * mu**2 * sp.diff(V * Om * sp.diff(Om, t), t)
assert zero(lhs - rhs - bdy)
assert not zero(lhs - V * (mu * Om)**2 * Rh / 2 - bdy)

# 2. Potential terms: only combinations are fixed by equality of actions.
h, lam, v, W, xi, L, w = sp.symbols('h lambda v W xi Lambda w')
with_term = (6 * xi - 1) * W * h - lam * (h - v**2 / 2)**2 - mu**2 * L
w2 = v**2 + (6 * xi - 1) * W / lam                                  # absorbed vev
L2 = L + lam * (v**4 - w2**2) / (4 * mu**2)                         # absorbed Lambda
absorbed = -lam * (h - w2 / 2)**2 - mu**2 * L2
assert zero(with_term - absorbed)
assert not zero((w2 - v**2).subs({xi: 0, W: 1, lam: 1}))

# 3. Curvature coupling in description E shifts the vacuum value with R(t).
R_, hh = sp.symbols('R hh')
pot = lam * (hh - v**2 / 2)**2 + xi * R_ * hh
hmin = sp.solve(sp.diff(pot, hh), hh)[0]
assert zero(hmin - (v**2 / 2 - xi * R_ / (2 * lam)))
n = sp.symbols('n', positive=True)
Rflrw = 6 * n * (2 * n - 1) / t**2                                  # a = t^n
assert not zero(sp.diff(Rflrw.subs(n, sp.Rational(2, 3)), t))

# 4. E7: vacuum Kasner satisfies Einstein's equations and has two redshift laws.
p = (sp.Rational(-1, 3), sp.Rational(2, 3), sp.Rational(2, 3))
g = sp.diag(-1, *[t**(2 * q) for q in p])
Ric, _, G = ricci_scalar(g, X)
assert Ric == sp.zeros(4)
k = sp.symbols('k1:4', real=True)
om = sp.sqrt(sum(k[i]**2 * t**(-2 * p[i]) for i in range(3)))       # comoving observer
U = [om] + [k[i] * t**(-2 * p[i]) for i in range(3)]                # k^mu
for m in range(4):
    acc = U[0] * sp.diff(U[m], t) + sum(G[m][i][j] * U[i] * U[j] for i in range(4) for j in range(4))
    assert zero(acc)
zx = om.subs({k[0]: 1, k[1]: 0, k[2]: 0, t: 1}) / om.subs({k[0]: 1, k[1]: 0, k[2]: 0, t: 8})
zy = om.subs({k[0]: 0, k[1]: 1, k[2]: 0, t: 1}) / om.subs({k[0]: 0, k[1]: 1, k[2]: 0, t: 8})
assert zero(zx - sp.Rational(1, 2)) and zero(zy - 4)

# 5. Tired light: I_nu/nu^3 gains s^3 when photon flux is kept and frequency drops.
s, nu = sp.symbols('s nu', positive=True)
I = sp.Function('I')
I_obs = I(s * nu)                 # I'(nu') dnu' = I(nu) dnu / s with nu = s nu'
assert zero(I_obs / nu**3 - s**3 * I(s * nu) / (s * nu)**3)

# 6. Two-state redshift coefficient, derived from logarithms.
s0, s1, A0, A1 = sp.symbols('s0 s1 A0 A1', positive=True)
beta = (A1 * s1 - A0 * s0) / (A1 - A0)
assert zero(beta - s0 - A1 / (A1 - A0) * (s1 - s0))
assert not zero((beta - s0).subs({s0: 0, s1: 1, A0: 1, A1: 2}))

# 7. dln(me/mp) = (1 - f_p) dln y at fixed Yukawa coupling.
y, a, c, Ye, Lam = sp.symbols('y a c Y_e Lambda', positive=True)
lnx = sp.log(Ye * y * Lam) - sp.log(a * Lam + c * y * Lam)
assert zero(y * sp.diff(lnx, y) - (1 - c * y / (a + c * y)))

print('PASS R229 review')
