"""R284 reviewer checks. Exact. Imports no author code and reads no register."""
import sympy as sp

t, s, a, g = sp.symbols('t s a gamma', real=True)
lam, mu, E, q, V, h, nu = sp.symbols('lambda mu E q V h nu', positive=True)

# 1. Phase rate for two states of equal K = H - mu N (decoupled piece).
N = sp.diag(0, 2)
Psi = sp.Matrix([[0, 1], [0, 0]])                 # removes two electrons
rho = sp.Matrix([[1, 1], [1, 1]]) / 2
assert N * Psi - Psi * N == -2 * Psi
sx_ = sp.Matrix([[0, 1], [1, 0]])


def amp(H):
    U = (-sp.I * H * t / lam).exp()
    return (rho * U.H * Psi * U).trace()


A = sp.simplify(amp(mu * N))
assert sp.simplify(sp.diff(A, t) + sp.I * 2 * mu / lam * A) == 0
# negative control (no CHG): H = mu N + J sx, rho stationary under K = H - mu N = J sx.
# The amplitude then does not rotate at 2 mu/lambda.
J = sp.Integer(1)
Hc = mu * N + J * sx_
Ac = amp(Hc.subs({mu: 1, lam: 1}))
res = (sp.diff(Ac, t) + sp.I * 2 / lam * Ac).subs(lam, 1)
assert abs(complex(res.subs(t, sp.Rational(7, 10)).evalf())) > 1e-3


# 2. A strictly 2 pi periodic Hamiltonian that still has 4 pi levels.
sz, sx = sp.diag(1, -1), sp.Matrix([[0, 1], [1, 0]])
H1 = E * sp.cos(g / 2) * (sp.cos(g / 2) * sz + sp.sin(g / 2) * sx)
assert sp.simplify(H1.subs(g, g + 2 * sp.pi) - H1) == sp.zeros(2)
v = sp.Matrix([sp.cos(g / 4), sp.sin(g / 4)])
assert sp.simplify((H1 * v - E * sp.cos(g / 2) * v).applyfunc(sp.expand_trig)) == sp.zeros(2, 1)
Ig = sp.diff(E * sp.cos(g / 2), g)                # current on the continued level
assert sp.simplify(Ig.subs(g, g + 2 * sp.pi) + Ig) == 0

# 3. A 2 pi periodic junction (I = sin gamma) with a periodic voltage of twice the
#    winding period has a line at f/2. s = omega t, gamma = s + a sin(s/2).
obs = sp.sin(s + a * sp.sin(s / 2))
first = sp.diff(obs, a).subs(a, 0)
coef = sp.integrate((first * sp.sin(s / 2)).rewrite(sp.exp).expand(), (s, 0, 4 * sp.pi)) / (2 * sp.pi)
assert sp.simplify(coef + sp.Rational(1, 2)) == 0          # -a/2, not zero
mean_rate = sp.integrate(1 + a * sp.cos(s / 2) / 2, (s, 0, 4 * sp.pi)) / (4 * sp.pi)
assert sp.simplify(mean_rate - 1) == 0                     # mean frequency is still f
# control: uniform gamma has no f/2 line
assert sp.integrate((sp.sin(s) * sp.sin(s / 2)).rewrite(sp.exp).expand(), (s, 0, 4 * sp.pi)) == 0

# 4. k pairs per field quantum. A first-order transition needs resonance w_g = k w_J.
k = sp.symbols('k', positive=True, integer=True)
lg = sp.symbols('lambda_g', positive=True)
wJ = q * V / lam
assert sp.solve(sp.Eq(k * q * V, lg * k * wJ), lg) == [lam]   # resonant: same constant for any k
# first-version model, now withdrawn (k = 2, lambda_g = 2 lambda): w_g = w_J is off resonance
wg = sp.solve(sp.Eq(2 * q * V, 2 * lam * sp.Symbol('w')), sp.Symbol('w'))[0]
assert sp.simplify(wg - wJ) == 0 and sp.simplify(2 * wJ - wg) != 0

# 5. Triangle closure does not contain h; K_J^2 R_K does.
e, hh = sp.symbols('e hbar_any', positive=True)
KJ, RK = 2 * e / hh, hh / e**2
assert sp.simplify(KJ * RK * e) == 2 and hh not in sp.simplify(KJ * RK * e).free_symbols
assert sp.simplify(KJ**2 * RK - 4 / hh) == 0

# 6. The vortex model: probe and junction voltages differ whenever nu != 0.
V_J = V - h * nu / q
assert sp.simplify(V - V_J) != 0

# Second round.
# 7. Fixed total charge: states |N1,N2> = |2,0>, |0,2>; Z = Psi1^dag Psi2 keeps the total.
m1, m2 = sp.symbols('mu1 mu2', positive=True)
ket20, ket02 = sp.Matrix([1, 0]), sp.Matrix([0, 1])
Z = ket20 * ket02.T                               # moves two electrons from piece 2 to piece 1
psi = (ket20 + ket02) / sp.sqrt(2)                # equal K, so stationary under K
Ht = sp.diag(2 * m1, 2 * m2)                      # H - K = mu1 N1 + mu2 N2 on these states
U = sp.diag(*[sp.exp(-sp.I * Ht[i, i] * t / lam) for i in range(2)])
z = sp.simplify((psi.T * U.H * Z * U * psi)[0])
assert sp.simplify(sp.diff(z, t) / z + sp.I * 2 * (m2 - m1) / lam) == 0

# 8. The triangle cancels h only if junction and Hall sample have the same h.
hJ, hH = sp.symbols('h_J h_H', positive=True)
assert sp.simplify((2 * e / hJ) * (hH / e**2) * e - 2 * hH / hJ) == 0

# 9. A modulated barrier is not fixed by gamma: same gamma mod 2 pi, different current.
b = sp.symbols('b', positive=True)
w, wd = 1, sp.Rational(1, 2)                      # sample frequencies
cur = lambda tt: (1 + b * sp.cos(wd * tt)) * sp.sin(w * tt + sp.pi / 2)
assert sp.simplify(cur(0) - cur(2 * sp.pi)) == 2 * b

print('PASS R284 review')
