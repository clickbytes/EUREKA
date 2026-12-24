"""R281 F01: weak-field support equation from the gravity equation, and its size."""
import sys
from pathlib import Path
import sympy as sp
sys.path.insert(0, str(Path(__file__).parent))
from common import lane_emden

t, x, y, z, c, G, eps = sp.symbols("t x y z c G epsilon", real=True)
X = [t, x, y, z]
Phi, Psi = sp.Function("Phi")(x, y, z), sp.Function("Psi")(x, y, z)
g = sp.diag(-(1 + 2 * eps * Phi / c**2) * c**2, *[1 - 2 * eps * Psi / c**2] * 3)
eta = sp.diag(-c**2, 1, 1, 1)
h = (g - eta).diff(eps)
inv = eta.inv()
# linearised Christoffel symbols and Ricci tensor
Gam = [[[sum(inv[a, d] * (h[d, b].diff(X[e]) + h[d, e].diff(X[b]) - h[b, e].diff(X[d]))
             for d in range(4)) / 2 for e in range(4)] for b in range(4)] for a in range(4)]
Ric = lambda b, e: sp.simplify(sum(Gam[a][b][e].diff(X[a]) - Gam[a][b][a].diff(X[e]) for a in range(4)))
lap = lambda f: sum(f.diff(v, 2) for v in (x, y, z))
assert sp.simplify(Ric(0, 0) - lap(Phi)) == 0
# trace reversed source for a fluid at rest: T_00 = rho c^4 (index down), T_ij = p delta_ij
rho, p = sp.symbols("rho p")
T = sp.diag(rho * c**4, p, p, p)
trace = sum(inv[a, a] * T[a, a] for a in range(4))
kappa = 8 * sp.pi * G / c**4
S00 = sp.expand(kappa * (T[0, 0] - eta[0, 0] * trace / 2))
assert sp.simplify(S00 - 4 * sp.pi * G * (rho + 3 * p / c**2)) == 0
assert sp.simplify(S00 - 4 * sp.pi * G * rho) != 0          # negative control

# conservation on the static metric: d_i p = -(rho c^2 + p) d_i ln sqrt(-g00), exact
N, P, E = sp.Function("N")(x), sp.Function("P")(x), sp.Function("E")(x)
gs = sp.diag(-N**2, 1, 1, 1)
Ginv = gs.inv()
C3 = [[[sum(Ginv[a, d] * (gs[d, b].diff(X[e]) + gs[d, e].diff(X[b]) - gs[b, e].diff(X[d]))
            for d in range(4)) / 2 for e in range(4)] for b in range(4)] for a in range(4)]
Tm = sp.diag(-E, P, P, P)          # mixed T^a_b
div1 = sum(Tm[a, 1].diff(X[a]) for a in range(4)) + sum(
    C3[a][a][d] * Tm[d, 1] - C3[d][a][1] * Tm[a, d] for a in range(4) for d in range(4))
assert sp.simplify(div1 - (P.diff(x) + (E + P) * N.diff(x) / N)) == 0

# virial for the n=3 star and the size of the pressure source
s = lane_emden()
xi, om = s["xi"], s["om"]
assert abs(om - 2.0182359) < 2e-6 and abs(xi - 6.89685) < 2e-5
# 3 int P dV = |Omega| = (3/2) G M^2 / R (standard polytrope result), compactness C=GM/Rc^2
# central P/rho c^2 = eps x/4 and C = (om/xi) eps x
ratio = 0.25 / (om / xi)
assert 0.853 < ratio < 0.855
print("PASS F01: Lap(Phi)=4 pi G (rho+3p/c^2); central p/(rho c^2)=%.3f C, mean 3p/(rho c^2)=1.5 C" % ratio)
