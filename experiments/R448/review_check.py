"""Independent review numbers for R448. No import from check.py or STO."""
from math import sqrt, hypot, pi, isclose

H0 = 70 / 3.0856775814e19 * 3.15576e7          # per year
N5, OM = 1.04e-16, 0.7


def q(A, Z):
    """Damour-Donoghue eqs 73-75 (u, d, e masses, nuclear binding included), F_A = 1."""
    return (0.093 - 0.036 * A**(-1 / 3) - 0.020 * (A - 2 * Z)**2 / A**2
            - 1.4e-4 * Z * (Z - 1) / A**(4 / 3) + 0.0017 * (A - 2 * Z) / A + 5.5e-4 * Z / A)


# N2
dq = q(47.9, 22) - q(195.1, 78)
N2 = (1.5e-15 + 2 * hypot(2.3e-15, 1.5e-15)) / abs(dq)

# Earth: mass fractions (McDonough-Sun style, rounded, from memory)
earth = [(.321, 55.85, 26), (.297, 16.0, 8), (.161, 28.09, 14), (.154, 24.3, 12), (.018, 58.7, 28),
         (.017, 40.08, 20), (.016, 26.98, 13), (.006, 32.06, 16)]
fE = sum(w * q(A, Z) for w, A, Z in earth) / sum(w for w, _, _ in earth)

# static field: delta phi / M = -alpha_E m /(4 pi M^2 r); Phi = -G m / r, G = 1/(8 pi M^2)
M, m, r, aE = 1.0, 3.0, 5.0, 0.7
dphi = -aE * m / (4 * pi * M * M * r)
Phi = -m / (8 * pi * M * M * r)
assert isclose(dphi / Phi, 2 * aE)

# Higgs portal c
assert isclose((2 / 9) / (1 - 2 / 9), 2 / 7)


def C(c, f, n2=N2):
    return H0 * sqrt(3 * n2 / (2 * abs(c + f)))


print(f"H0={H0:.4e}/yr  dq(Ti-Pt)={dq:.3e}  N2={N2:.3e}  f_Earth(u,d,binding)={fE:.4f}")
for name, c in (("portal", 2 / 7), ("v alone", 0.0), ("gluon", -1.0)):
    for f in (0.048, 0.093, fE, fE + 0.045, fE + 0.061):
        cp = C(c, f) * sqrt(OM)
        print(f"{name:8s} f={f:.3f} beta={sqrt(N2/(2*abs(c+f))):.3e} C={C(c,f):.3e} "
              f"C'={cp:.3e} 1+w0*={(N5/cp)**2:.3f}")

# loophole c = -f_E: Sun as source. f_Sun by composition (He-4 value is outside the formula's range)
f_H = 0.048 - 0.0017 + 5.5e-4
fS = 0.74 * f_H + 0.24 * q(4, 2) + 0.02 * q(16, 8)
dq_BeTi = abs(q(9.0, 4) - q(47.9, 22))
print(f"f_Sun={fS:.4f}  f_Sun-f_E={fS-fE:.4f}  dq(Be-Ti)={dq_BeTi:.4f}")
beta_p = sqrt(N2 / (2 * (2 / 7 + fE)))
for eta_sun in (5e-14, 1e-13, 6e-13):          # assumed sizes of a solar-source Eotvos limit
    beta_s = sqrt(eta_sun / (2 * abs(fS - fE) * dq_BeTi))
    print(f"eta_sun={eta_sun:.0e}: beta<{beta_s:.2e}  C={beta_s*H0*sqrt(3):.1e}  x portal {beta_s/beta_p:.1f}")

# two fields, common c: Cauchy-Schwarz
import random
random.seed(1)
for _ in range(1000):
    b = [random.gauss(0, 1) for _ in range(2)]
    v = [random.gauss(0, 1) for _ in range(2)]
    assert abs(b[0]*v[0] + b[1]*v[1]) <= hypot(*b) * hypot(*v) + 1e-12

# claim as stated (f_E = 0.048)
assert isclose(C(2/7, .048, 2.5e-12), 2.40e-16, rel_tol=5e-3)
assert isclose(C(0, .048, 2.5e-12), 6.33e-16, rel_tol=5e-3)
assert isclose(C(-1, .048, 2.5e-12), 1.42e-16, rel_tol=5e-3)
assert isclose(abs(dq), 2.83e-3, rel_tol=1e-2) and 0.075 < fE < 0.09
print("PASS R448 review")
