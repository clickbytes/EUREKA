"""R284 F01: exact finite model of the phase rate. Negative controls included."""
import sympy as sp

t = sp.symbols('t', real=True)
lam, mu = sp.symbols('lambda mu', positive=True)
Ne = 2
states = [0, 1, 2, 3, 4]                      # electron number
N = sp.diag(*states)
Psi = sp.zeros(5)
for n in states:
    if n >= Ne:
        Psi[n - Ne, n] = 1                    # removes Ne electrons
assert N * Psi - Psi * N == -Ne * Psi

# H conserves N; levels 2 and 4 have equal K = H - mu N
extra = [sp.Integer(0), 5, 1, 7, 1]
H = sp.diag(*[mu * n + extra[n] for n in states])
K = H - mu * N
assert K[2, 2] == K[4, 4]
rho = sp.zeros(5)
rho[2, 2] = rho[4, 4] = rho[2, 4] = rho[4, 2] = sp.Rational(1, 2)
assert rho * K == K * rho and rho.eigenvals()[1] == 1


def amp(G):
    U = sp.diag(*[sp.exp(-sp.I * G[n, n] * t) for n in states])
    return sp.simplify((rho * U.H * Psi * U).trace())


A = amp(H / lam)
assert sp.simplify(A - amp(sp.zeros(5)) * sp.exp(-sp.I * Ne * mu * t / lam)) == 0
assert sp.simplify(sp.diff(A, t) / A + sp.I * Ne * mu / lam) == 0

# negative control 1: without EGN (generator nonlinear in energy) the rate depends on N
beta = sp.symbols('beta', positive=True)
H0 = sp.diag(*[mu * n for n in states])
G = (H0 + beta * H0**2) / lam
B = amp(G)
rate = sp.simplify(sp.I * sp.diff(B, t) / B)
assert sp.simplify(rate - (Ne * mu / lam) * (1 + beta * mu * 6)) == 0
assert sp.simplify(rate - Ne * mu / lam) != 0

# gauge invariance of gamma (1D link), and failure for a mismatched charge
q, x, s = sp.symbols('q x s', real=True)
chi = sp.Function('chi')
A_ = sp.Function('a')
dA = sp.diff(chi(x), x)
shift = q * (chi(1) - chi(0)) / lam - (q / lam) * sp.integrate(dA, (x, 0, 1))
assert sp.simplify(shift) == 0
kappa = sp.symbols('kappa', positive=True)
bad = q * (chi(1) - chi(0)) / lam - ((1 + kappa) * q / lam) * sp.integrate(dA, (x, 0, 1))
assert sp.simplify(bad) != 0

# sign: theta_j' = -Ne mu_j / lam gives gamma' = qV/lam with q = -Ne e, V = (mu2-mu1)/e
m1, m2, e = sp.symbols('m1 m2 e', positive=True)
assert sp.simplify((-Ne * m2 / lam + Ne * m1 / lam) - (-Ne * e) * ((m2 - m1) / e) / lam) == 0
# fixed total charge: two pieces, only <Psi1^dag Psi2> is nonzero
m1, m2 = sp.symbols('mu1 mu2', positive=True)
P2 = sp.Matrix([[0, 1], [0, 0]])                        # removes a pair (basis: 0 or 1 pair)
n2 = sp.diag(0, 2)
I2 = sp.eye(2)
N1, N2 = sp.kronecker_product(n2, I2), sp.kronecker_product(I2, n2)
Z = sp.kronecker_product(P2.T, P2)
assert (N1 + N2) * Z == Z * (N1 + N2)
psi = sp.Matrix([0, 1, 1, 0]) / sp.sqrt(2)              # total charge fixed at 2
state = psi * psi.T
U2 = sp.diag(*[sp.exp(-sp.I * (m1 * N1[i, i] + m2 * N2[i, i]) * t / lam) for i in range(4)])
z = sp.simplify((state * U2.H * Z * U2).trace())
assert z != 0 and sp.simplify(sp.diff(z, t) / z + sp.I * 2 * (m2 - m1) / lam) == 0
assert (state * sp.kronecker_product(P2, I2)).trace() == 0
# time-dependent potential
f = sp.Function('F')(t)                                  # F = integral of mu dt
phase = sp.exp(-sp.I * 2 * f / lam)
assert sp.simplify(sp.diff(phase, t) / phase + sp.I * 2 * sp.diff(f, t) / lam) == 0
print('F01 ok')
