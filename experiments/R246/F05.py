"""R246 F05: horizon as a bath. Units hbar = c = k = 1."""
import sympy as sp

G, M, e, beta, E = sp.symbols("G M epsilon beta E", positive=True)
S = 4 * sp.pi * G * E**2
expo = sp.expand(S.subs(E, M - e) - S.subs(E, M))
assert sp.simplify(expo - (-8 * sp.pi * G * M * e + 4 * sp.pi * G * e**2)) == 0
assert sp.simplify(expo.coeff(e, 1) + S.diff(E).subs(E, M)) == 0
assert expo.coeff(e, 2) != 0                                  # not exactly Boltzmann
T = 1 / S.diff(E)
C = sp.simplify(1 / T.diff(E))
assert sp.simplify(C + 8 * sp.pi * G * E**2) == 0              # negative heat capacity
assert sp.limit(S - beta * E, E, sp.oo) == sp.oo               # canonical integral diverges
# negative control: a bath with concave entropy has positive heat capacity
S2 = sp.sqrt(E)
assert sp.simplify(1 / (1 / S2.diff(E)).diff(E)).is_positive
# order of magnitude of T_H for 30 solar masses, SI
hbar, c, GN, kB, Ms = 1.054571817e-34, 299792458.0, 6.6743e-11, 1.380649e-23, 1.989e30
TK = hbar * c**3 / (8 * float(sp.pi) * GN * 30 * Ms * kB)
assert 2.0e-9 < TK < 2.1e-9
print("PASS F05")
