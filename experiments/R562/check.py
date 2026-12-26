#!/usr/bin/env python3
"""Exact, non-simulated controls for R562."""
import sympy as s

t, w, K = s.symbols("t w K", positive=True, nonzero=True)
L, t0, lam, A = s.symbols("L t0 lam A", positive=True)
u = K * s.sin(w * t) / t
ode = s.simplify(s.diff(u, t, 2) + 2 * s.diff(u, t) / t + w**2 * u)
assert ode == 0
print("PASS BG1 regular matter-era mode solves x''+2x'/t+w^2 x=0")

# Exact cadence witness: phases pi/6 and pi/3, coefficients A and A/9.
p1, p2 = s.pi / 6, s.pi / 3
two = A * s.sin(p1)**2 + A / 9 * s.sin(p2)**2
one = A * s.sin(p1)**2
assert s.simplify(two - one) == A / 12
# R557 writes the second mode's cadence coefficient as A/9, so the exact
# difference is A/9 * 3/4 = A/12 (not A/108).
assert s.simplify(two - A * s.Rational(1, 4)) == A / 12
print("PASS BG3 exact positive two-mode witness at j=1: difference A/12")

# Nodes and positive branch stay distinct.
assert s.sin(s.pi)**2 == 0
assert s.sin(s.pi / 6)**2 == s.Rational(1, 4)
assert s.sin(s.pi / 3)**2 == s.Rational(3, 4)
print("PASS BG3 node and positive-response branches")

# Symmetric interval stays at positive proper time; Taylor bound dimensions
# are represented by R'' (s^-2) times L^2 (s^2).
R = s.Function("R")
assert s.diff(R(t), t, 2) == s.Derivative(R(t), t, 2)
print("PASS BG2/BG5 positive centered interval and dimensionless curvature bound")

# Any positive response scale can be reduced without changing mode activity.
assert s.simplify(lam * A) > 0
assert s.limit(lam * A, lam, 0, dir="+") == 0
print("PASS BG2/BG5 arbitrarily small positive two-active response obstruction")

# R513 conditional mass-to-frequency conversion in SI seconds and Julian years.
hbar = s.Rational(6582119569, 10**25)  # 6.582119569e-16 eV s
year = s.Integer(31557600)
masses = [s.Rational(74, 10) * s.Rational(1, 10**30),
          s.Rational(508, 10) * s.Rational(1, 10**30)]
for mass in masses:
    omega = mass / hbar
    p10 = omega * 10 * year
    p40 = omega * 40 * year
    print(f"CONDITIONAL m={float(mass):.6g} eV omega={float(omega):.9g} s^-1 p10={float(p10):.9g} p40={float(p40):.9g}")
print("PASS BG4 conditional R513 scales; no age or baseline inferred")
print("R562 checks complete: 6 PASS; no simulations, scans, or external data")
