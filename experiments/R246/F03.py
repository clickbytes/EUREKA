"""R246 F03: which function of the area. Units hbar = c = k = 1."""
import itertools
import sympy as sp
from geom import curvature

t, r, th, ph, ps = sp.symbols("t r theta phi psi")
al = sp.Symbol("alpha", positive=True)
F = sp.Function("f")(r)

# D=5 Einstein-Gauss-Bonnet field equation on the static metric
g = sp.diag(-F, 1 / F, r**2, r**2 * sp.sin(th) ** 2, r**2 * sp.sin(th) ** 2 * sp.sin(ph) ** 2)
x = [t, r, th, ph, ps]
gi, _, Rm, Ric, R = curvature(g, x)
n = 5
up = [gi[i, i] for i in range(n)]
low = {k: g[k[0], k[0]] * v for k, v in Rm.items()}
Riem2 = sp.simplify(sum(v**2 * up[a] * up[b] * up[c] * up[d] for (a, b, c, d), v in low.items()))
Ric2 = sp.simplify(sum(Ric[a, b] ** 2 * up[a] * up[b] for a in range(n) for b in range(n)))
GB = R**2 - 4 * Ric2 + Riem2


def E(m):
    G1 = Ric[m, m] - g[m, m] * R / 2
    H = 2 * (R * Ric[m, m]
             - 2 * sum(Ric[m, a] ** 2 * up[a] for a in range(n))
             - 2 * sum(low.get((m, a, m, b), 0) * Ric[a, b] * up[a] * up[b] for a in range(n) for b in range(n))
             + sum(low.get((m, a, b, c), 0) ** 2 * up[a] * up[b] * up[c]
                   for a, b, c in itertools.product(range(n), repeat=3))) - g[m, m] * GB / 2
    return sp.simplify(G1 + al * H)


first_integral = r**2 * (1 - F) + 2 * al * (1 - F) ** 2
Ett_mixed = sp.simplify(E(0) * up[0])
assert sp.simplify(Ett_mixed + sp.Rational(3, 2) * sp.diff(first_integral, r) / r**3) == 0

rh, mu = sp.symbols("r_h mu", positive=True)
G = sp.Symbol("G", positive=True)
fp = 2 * rh / (rh**2 + 4 * al)                       # f'(r_h)
assert sp.simplify(sp.diff(first_integral, r).subs({F.diff(r): fp, F: 0}).subs(r, rh)) == 0
M = 3 * sp.pi * (rh**2 + 2 * al) / (8 * G)           # M = 3 pi mu/(8G), imported
T = fp / (4 * sp.pi)
dS = sp.simplify(sp.diff(M, rh) / T)
area = 2 * sp.pi**2 * rh**3
S = area / (4 * G) * (1 + 12 * al / rh**2)
assert sp.simplify(dS - sp.diff(S, rh)) == 0
assert sp.simplify(dS - sp.diff(area / (4 * G), rh)) != 0      # negative control: not A/4G

# R + a R^2 in D=4: Schwarzschild is Ricci flat, so it solves the equations and f'(R)=1
m = sp.Symbol("m", positive=True)
fs = 1 - 2 * m / r
_, _, _, Ric4, R4 = curvature(sp.diag(-fs, 1 / fs, r**2, r**2 * sp.sin(th) ** 2), [t, r, th, ph])
assert Ric4 == sp.zeros(4) and R4 == 0

# Schwarzschild-(anti-)de Sitter: dM = T dS gives A/4G for every Lambda
L = sp.Symbol("Lambda", real=True)
Msds = rh * (1 - L * rh**2 / 3) / (2 * G)
fsds = 1 - 2 * G * Msds / r - L * r**2 / 3
Tsds = fsds.diff(r).subs(r, rh) / (4 * sp.pi)
assert sp.simplify(sp.diff(Msds, rh) / Tsds - sp.diff(sp.pi * rh**2 / G, rh)) == 0

# D=3 (BTZ): S = 2 pi r_h/4G
l = sp.Symbol("l", positive=True)
Mb = rh**2 / (8 * G * l**2)
Tb = (r**2 / l**2 - 8 * G * Mb).diff(r).subs(r, rh) / (4 * sp.pi)
assert sp.simplify(sp.diff(Mb, rh) / Tb - 2 * sp.pi / (4 * G)) == 0

# 2D dilaton gravity: f = w(X) - mu, M = mu/(16 pi G) (imported normalization)
X = sp.Symbol("X", positive=True)
w = sp.Function("w")(X)
assert sp.simplify(sp.diff(w / (16 * sp.pi * G), X) / (w.diff(X) / (4 * sp.pi)) - 1 / (4 * G)) == 0
# choose w = X^4: S is proportional to M^(1/4), not to M^2
Mx = X**4 / (16 * sp.pi * G)
assert sp.simplify((X / (4 * G)) ** 4 / Mx - sp.pi / (16 * G**3)) == 0
# D=4 scalar-tensor Gauss-Bonnet limit (Lu and Pang, eqs. 18, 19, 23), G = 1, k = 1
M4 = sp.Symbol("M", positive=True)
s = sp.sqrt(1 + 8 * al * M4 / r**3)
f4 = 1 + r**2 / (2 * al) * (1 - s)
eq18 = r**2 * (r * f4.diff(r) + f4 - 1) + al * (f4 - 1) * (f4 - 1 - 2 * r * f4.diff(r))
assert sp.simplify(eq18) == 0
root = 1 + 2 * al / rh**2                          # s on the horizon
Mh = (rh**2 + al) / (2 * rh)
assert sp.simplify(root**2 - (1 + 8 * al * Mh / rh**3)) == 0
assert sp.simplify(1 + rh**2 / (2 * al) * (1 - root)) == 0
S_ = sp.Symbol("s", positive=True)
fp4 = f4.diff(r).subs(s, S_).subs({M4: Mh, S_: root}).subs(r, rh)
dS4 = sp.simplify(sp.diff(Mh, rh) / (fp4 / (4 * sp.pi)))
assert sp.simplify(dS4 - sp.diff(sp.pi * rh**2 + 4 * sp.pi * al * sp.log(rh), rh)) == 0
assert sp.simplify(dS4 - sp.diff(sp.pi * rh**2, rh)) != 0        # not A/4
assert sp.limit((f4 - 1) * r, r, sp.oo) == -2 * M4
# smooth scalar for lambda = -1/l^2 (eq. 19): (r phi' - 1)^2 f = 1 + lambda r^2 exp(-2 phi)
ell = sp.Symbol("ell", positive=True)
h, psi = sp.Function("h", positive=True)(r), sp.Function("psi")(r)
phi = sp.log(r * sp.cosh(psi) / ell)
dphi = phi.diff(r).subs(psi.diff(r), 1 / (r * sp.sqrt(h)))
res = (r * dphi - 1) ** 2 * h - (1 - r**2 * sp.exp(-2 * phi) / ell**2)
assert sp.simplify(res.rewrite(sp.exp)) == 0
assert sp.simplify(sp.exp(-2 * phi).subs(psi, 0) * 4 * sp.pi * r**2 - 4 * sp.pi * ell**2) == 0   # constant Wald term
print("PASS F03")
