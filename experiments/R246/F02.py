"""R246 F02: entropy from the first law. Units hbar = c = k = 1."""
import sympy as sp

G, M, m, lam, al, Q, r = sp.symbols("G M m lambda alpha Q r", positive=True)
T = 1 / (8 * sp.pi * G * M)
A = 4 * sp.pi * (2 * G * M) ** 2
S = sp.integrate((1 / T).subs(M, m), (m, 0, M))
assert sp.simplify(S - 4 * sp.pi * G * M**2) == 0
assert sp.simplify(S - A / (4 * G)) == 0
# energy lambda*M gives lambda A/4G
assert sp.simplify(sp.integrate((lam / T).subs(M, m), (m, 0, M)) - lam * A / (4 * G)) == 0
# negative control: temperature 2 T_H does not give A/4G
assert sp.simplify(sp.integrate((1 / (2 * T)).subs(M, m), (m, 0, M)) - A / (4 * G)) != 0

# 4D Gauss-Bonnet term: Wald entropy (imported) A/4G + (alpha/2G) * int R2, R2 = 2/r^2
int_R2 = sp.simplify(2 / r**2 * 4 * sp.pi * r**2)
assert int_R2 == 8 * sp.pi
shift = al / (2 * G) * int_R2
assert sp.simplify(shift - 4 * sp.pi * al / G) == 0
assert sp.diff(shift, r) == 0                 # invisible to dM = T dS

# Reissner-Nordstrom, G = 1: S = pi r+^2 obeys dM = T dS; S(T=0) = pi Q^2
rp = sp.Symbol("rp", positive=True)
Mrp = (rp + Q**2 / rp) / 2
f = 1 - 2 * Mrp / r + Q**2 / r**2
Trn = sp.simplify(f.diff(r).subs(r, rp) / (4 * sp.pi))
assert sp.simplify(sp.diff(Mrp, rp) - Trn * sp.diff(sp.pi * rp**2, rp)) == 0
assert sp.simplify(Trn.subs(rp, Q)) == 0
assert sp.diff((sp.pi * rp**2).subs(rp, Q), Q) != 0
print("PASS F02")
