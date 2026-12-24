"""R228/F05: coupling from the Newtonian limit; PPN values of the Einstein exterior."""
import sympy as sp

from curv import riemann, static_weak

(X, Y, Z), Phi, Psi, Ric, R, G, lap = static_weak()
# Trace-reversed 00 equation: R_00 = kappa rho/2 (c = 1) for dust, and R_00 = lap Phi
assert sp.expand(Ric[0, 0] - lap(Phi)) == 0
rho, GN, kappa, Lam, M = sp.symbols("rho G kappa Lambda M", positive=True)
# R_mn - Lambda g_mn = kappa (T_mn - g_mn T/2): R_00 = kappa rho/2 - Lambda
T00, T = rho, -rho
R00 = kappa * (T00 - (-1) * T / 2) + Lam * (-1)
assert sp.expand(R00 - (kappa * rho / 2 - Lam)) == 0
assert sp.solve(sp.Eq(kappa * rho / 2, 4 * sp.pi * GN * rho), kappa) == [8 * sp.pi * GN]
# exterior with Lambda (c = 1)
r = sp.sqrt(X**2 + Y**2 + Z**2)
ext = -GN * M / r - Lam * r**2 / 6
assert sp.simplify(lap(ext) + Lam) == 0

# ij equations with Lambda: G_ij + Lambda delta_ij = 0 outside matter
r2 = X**2 + Y**2 + Z**2
phiL, psiL = -Lam * r2 / 6, Lam * r2 / 12
for i in range(3):
    for j in range(3):
        eq = G[i + 1, j + 1].subs({Phi: phiL, Psi: psiL}).doit() + (Lam if i == j else 0)
        assert sp.simplify(eq) == 0
assert sp.simplify(G[0, 0].subs(Psi, psiL).doit() - Lam) == 0          # G_00 + Lambda g_00 = 0
assert sp.simplify(psiL - phiL) != 0

# Schwarzschild in isotropic radius solves R_mn = 0
t, rr, th, ph, m = sp.symbols("t r theta phi m", positive=True)
A = ((1 - m / (2 * rr)) / (1 + m / (2 * rr))) ** 2
B = (1 + m / (2 * rr)) ** 4
g = sp.diag(-A, B, B * rr**2, B * rr**2 * sp.sin(th) ** 2)
_, ric, S, _ = riemann(g, [t, rr, th, ph])
assert ric == sp.zeros(4)
U = sp.Symbol("U")   # m / r
g00 = sp.series(-((1 - U / 2) / (1 + U / 2)) ** 2, U, 0, 3).removeO()
gij = sp.series((1 + U / 2) ** 4, U, 0, 2).removeO()
assert sp.expand(g00 - (-1 + 2 * U - 2 * U**2)) == 0     # beta = 1
assert sp.expand(gij - (1 + 2 * U)) == 0                 # gamma = 1

print("PASS F05")
