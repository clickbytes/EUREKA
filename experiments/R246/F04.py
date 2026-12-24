"""R246 F04: from local horizon entropy to the field equations."""
import sympy as sp
from geom import curvature

# Entropy density F(lambda) on a shear-free patch in D dimensions
D, F, F1, F2, Rkk = sp.symbols("D F F1 F2 Rkk")
theta = -F1 / F                                   # entropy stationary at p
theta1 = -theta**2 / (D - 2) - Rkk                # Raychaudhuri, sigma = 0
second = theta1 * F + theta * F1 + F2
want = -F * Rkk + F2 - (D - 1) / (D - 2) * F1**2 / F
assert sp.simplify(second - want) == 0
assert sp.simplify(want.subs({D: 4}) - (-F * Rkk + F2 - sp.Rational(3, 2) * F1**2 / F)) == 0
assert sp.simplify(want - (-F * Rkk + F2)) != 0   # negative control

# S_ab k^a k^b = 0 on the whole null cone forces S_ab = Phi g_ab
S = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f"s{min(i, j)}{max(i, j)}"))
dirs = []
for i in range(1, 4):
    for sg in (1, -1):
        v = [1, 0, 0, 0]; v[i] = sg; dirs.append(v)
for i, j in ((1, 2), (1, 3), (2, 3)):
    for si in (1, -1):
        v = [1, 0, 0, 0]; v[i] = si * sp.Rational(3, 5); v[j] = sp.Rational(4, 5); dirs.append(v)
eqs = [(sp.Matrix(v).T * S * sp.Matrix(v))[0] for v in dirs]
sol = sp.solve(eqs, list(S.free_symbols), dict=True)[0]
S0 = S.subs(sol)
assert S0 == S0[0, 0] * sp.diag(1, -1, -1, -1)
# negative control: x-directed horizons only leave a transverse stress free
p = sp.Symbol("p", positive=True)
Tt = sp.diag(0, 0, p, 0)
for sg in (1, -1):
    k = sp.Matrix([1, sg, 0, 0])
    assert (k.T * Tt * k)[0] == 0
ky = sp.Matrix([1, 0, 1, 0])
assert (ky.T * Tt * ky)[0] != 0

# Trace identity at omega = -(D-1)/(D-2): the scalar equation is algebraic
om, box, X, V, V1, R, kT = sp.symbols("omega box X V V1 R kT")
trace = F * R * (1 - D / 2) - kT - om * (1 - D / 2) * X + (D - 1) * box + D * V / 2
scalar = R * F + 2 * om * box - om * X - F * V1      # F times the scalar equation
combo = sp.expand(trace + (D / 2 - 1) * scalar)
assert sp.simplify(combo - (-kT + box * ((D - 1) + om * (D - 2)) + D * V / 2 - (D / 2 - 1) * F * V1)) == 0
lam = sp.Symbol("lambda", positive=True)
Vq = lam * (F - 1) ** 2
assert sp.simplify(2 * Vq - F * Vq.diff(F) - (-2 * lam * (F - 1))) == 0

# Divergence identity of the omega theory on flat FRW, F = F(t)
t, x, y, z = sp.symbols("t x y z")
a = sp.Function("a")(t)
Ff = sp.Function("F")(t)
Vf = sp.Function("V")(Ff)
g = sp.diag(-1, a**2, a**2, a**2)
c = [t, x, y, z]
gi, Gm, _, Ric, Rs = curvature(g, c)
dF = [sp.diff(Ff, v) for v in c]
hess = sp.Matrix(4, 4, lambda i, j: sp.diff(Ff, c[i], c[j]) - sum(Gm[k][i][j] * dF[k] for k in range(4)))
bx = sum(gi[i, i] * hess[i, i] for i in range(4))
X2 = sum(gi[i, i] * dF[i] ** 2 for i in range(4))
w = -sp.Rational(3, 2)
E = sp.Matrix(4, 4, lambda i, j: Ff * (Ric[i, j] - g[i, j] * Rs / 2) - w / Ff * (dF[i] * dF[j] - g[i, j] * X2 / 2)
              - hess[i, j] + g[i, j] * bx + g[i, j] * Vf / 2)
Em = gi * E                                            # E^i_j
div0 = sum(sp.diff(Em[i, 0], c[i]) + sum(Gm[i][i][k] * Em[k, 0] - Gm[k][i][0] * Em[i, k] for k in range(4))
           for i in range(4))
scal = Rs + 2 * w * bx / Ff - w * X2 / Ff**2 - Vf.diff(Ff)
assert sp.simplify(div0 + Ff.diff(t) * scal / 2) == 0

# The omega = -3/2 cosmology with dust is not Einstein's: H^2 is not linear in rho
H_, d = sp.symbols("H delta")
e00 = sp.simplify(E[0, 0].subs(Vf, lam * (Ff - 1) ** 2).doit())
e00 = e00.subs(Ff.diff(t, 2), sp.Symbol("F2"))
e00 = e00.subs(Ff.diff(t), -3 * H_ * d).subs(a.diff(t), H_ * a).subs(Ff, 1 + d)
want00 = 3 * H_**2 * (1 + d - 3 * d / 2) ** 2 / (1 + d) - lam * d**2 / 2
assert sp.simplify(e00 - want00) == 0
H2 = sp.solve(want00 - 2 * lam * d, H_**2)[0]          # kappa rho = 2 lambda delta
assert sp.simplify(H2 - lam * d * (4 + d) * (1 + d) / (6 * (1 - d / 2) ** 2)) == 0
assert sp.simplify(sp.diff(H2, d, 2)) != 0

# Temperature T = F*T_Unruh with area entropy: G + Lambda(t) g = kappa T / F, dust
kap, rho0 = sp.symbols("kappa rho0", positive=True)
Lam = sp.Function("L")(t)
rho = rho0 / a**3
H = a.diff(t) / a
Lprime = -kap * rho * sp.diff(1 / Ff, t)
fried = 3 * H**2 - kap * rho / Ff - Lam
dfried = sp.diff(fried, t).subs(Lam.diff(t), Lprime)
# second Friedmann equation (pressure zero) implies the derivative of the first
addot = sp.solve(-2 * a.diff(t, 2) / a - H**2 + Lam, a.diff(t, 2))[0]
res = sp.simplify(dfried.subs(a.diff(t, 2), addot).subs(Lam, 3 * H**2 - kap * rho / Ff))
assert res == 0
assert Lprime != 0
print("PASS F04")
