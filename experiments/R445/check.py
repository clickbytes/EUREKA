"""R445: independent recomputation of numbers in R441 and R439. Order of magnitude only."""
from math import comb, cos, log, pi, asinh, sqrt

N, M, rho = 10, 2.4e18, 2.8e-47            # GeV, GeV^4
e2, vh2 = 8.9e-6 * 88.0**2, 246.0**2 / 2
assert 1.1e-38 < e2 / M**2 < 1.3e-38

# A: trilinear, and Z_N-allowed Phi^N term (one copy of it, c = 1, |Phi| = M/sqrt2)
mu = e2 / (sqrt(2) * M)
print(f"mu={mu*1e9:.2e} eV; M^4 2^(-N/2)/rho={M**4*2**(-N/2)/rho:.1e} (x2 with h.c.)")

# B: vector-like fermions; suppression factor summed over N copies
F = N * 2**(1 - N) * sum(comb(4, l) * (-1)**l / (N - l) for l in range(5))
F2 = N * 2**(1 - N) * 24 / (N * (N-1) * (N-2) * (N-3) * (N-4))
assert abs(F - F2) < 1e-12
def B(mf, k=1.0):
    return mf**4 * F * (k * 2 * pi**2 * e2 / mf**2)**N / (8 * pi**2) / rho
print(f"F(N)={F:.3e}; B(1TeV)={B(1e3):.1e}; B(300)={B(300):.0f}; V=rho at M_F={300*B(300)**(1/16):.0f} GeV")
for k in (1/6, 6):
    print(f"  loop coefficient x{k:.2f}: B(1TeV)={B(1e3,k):.1e}, threshold {300*B(300,k)**(1/16):.0f} GeV")

# C: one light flavour, m_L = Lambda
def C(L):
    m = e2 / L**3 * (vh2 + L**2 / (16 * pi**2))
    return N * L**4 * (m / L)**N / rho, m
for L in (174, 1e3, 1e4):
    r, m = C(L); print(f"C: Lambda={L:g} m={m:.2e} GeV  N V/rho={r:.1e}")
assert C(174)[0] > 1 > C(177)[0]

# D and the general-z statement
print(f"z=0.47: Lambda_max={(rho/0.47**N)**0.25*1e9:.4f} eV")
print(f"two flavours at Lambda=175 GeV need z < {(rho/175**4)**(1/N):.1e}")
# generic and Higgs loop
for g in (1, 1/(16*pi**2)):
    print(f"g={g:.3g}: Lambda_min={((e2/g)**N/rho)**(1/(2*N-4)):.0f} GeV")
print(f"UV/IR at 1 TeV = {(88/1000)**(2*N-4):.1e}")

# B-note: lookback 1.8 Gyr in flat LCDM, H0=70, Om=0.3
H0, om = 70 / 3.0857e19 * 3.1557e16, 0.3      # per Gyr
def age(z):
    return 2 / (3 * H0 * sqrt(1-om)) * asinh(sqrt((1-om)/om) * (1+z)**-1.5)
lo, hi = 0.0, 1.0
for _ in range(60):
    mid = (lo+hi)/2
    lo, hi = (mid, hi) if age(0)-age(mid) < 1.8 else (lo, mid)
print(f"z(1.8 Gyr)={lo:.3f}; age={age(0):.2f} Gyr")
assert 0.13 < lo < 0.15
rate = 4e-9 / 1.8e9
print(f"Oklo average rate={rate:.2e}/yr; clocks/Oklo={1.04e-16/rate:.0f}; clocks win for onset < {4e-9/1.04e-16/1e6:.0f} Myr ago")

# STO N12 window edge against Oklo and methanol (envelope, quadratic coupling)
m = 7.4e-30 / 6.582e-16 * 3.1557e7            # per yr
A0 = 1.04e-16 / m
print(f"N12 lower edge: A0={A0:.1e}; at Oklo {A0*1.14**3:.1e} (<4e-9); at z=0.89 {A0*1.89**3:.1e} (<4.2e-7)")
assert A0*1.14**3 < 4e-9 and A0*1.89**3 < 4.2e-7
# STO N9 upper edge (lifetime 0.82 Gyr, Delta=1e-2) at the Oklo time
a = 1e-2 * (1.14/1101)**1.5 * 2.718281828**(-(13.8-1.8)/(2*0.82))
print(f"N9 upper edge amplitude at Oklo {a:.1e} (<4e-9)")
assert a < 4e-9
print("PASS R445")
