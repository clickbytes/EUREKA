"""R444: independent recomputation of STO's N2, N5, N6 numbers (STO origin/main 1e99ddb). No STO import."""
from math import sqrt, hypot

def close(x, y, tol=0.03):
    assert abs(x / y - 1) < tol, (x, y)

# N2: MICROSCOPE, DD charges (eqs. 73-75) as typed in STO proofs/core_numbers.py
def q_higgs(A, Z):
    qm = -0.036 * A**(-1/3) - 1.4e-4 * Z * (Z - 1) / A**(4/3) + 0.093 - 0.020 * (A - 2*Z)**2 / A**2
    return qm + 0.0017 * (A - 2*Z) / A + 5.5e-4 * Z / A
dq = abs(q_higgs(47.9, 22) - q_higgs(195.1, 78))
eta = 1.5e-15 + 2 * hypot(2.3e-15, 1.5e-15)
N2 = eta / dq
close(N2, 2.5e-12)
close(N2 * 6.96e-10, 1.7e-21); close(N2 * 9.87e-9, 2.4e-20)

# N4 (side check of plan.md:11)
dqn = sqrt(2) * 0.02
cancel = (N2 / dqn) / (0.093 * dqn)
close(cancel, 3.3e-8)

# N5
K_CS = 1 - 0.048 + 0.002
N5 = (3.1e-17 + 2 * 3.4e-17) / K_CS
close(N5, 1.04e-16, 0.005)
for fp in (0.093, 0.109):                         # strange quark following v
    assert 1.08e-16 < (9.9e-17) / (1 - fp + 0.002) < 1.12e-16
quasar = 5e-6 / 0.952
close(quasar, 5.3e-6, 0.01)                       # published mu limit 5e-6 (3 sigma) -> v/Lambda
cmb = 0.0039 + 2 * 0.0074
close(cmb, 1.9e-2, 0.02)
assert cmb / quasar > 3000
pot = (7e-8 + 2 * 45e-8) / 0.952
close(pot, 1.0e-6, 0.03); close(pot / N2, 4e5, 0.05)

# N6
eps = 5e-12 / 4.707072615078
close(eps, 1.06e-12, 0.005)
KQ, KA = 1.19e4, 0.82e4
close(1.45 * (-KA - 1), -KQ, 0.01)
one_year = 2 * sqrt(2) * eps / KQ
close(one_year, 2.525e-16, 0.01)
close(one_year / N5, 2.4, 0.02)                    # theory.md: right
OLD = 8.4e-17
close(one_year / OLD, 3.0, 0.02)                   # plan.md:275 "about 3 years": old N5
floor = KA * (1.0e-18 + 2 * 1.1e-18) / KQ
close(floor, 2.2e-18, 0.02)
close(N5 / floor, 47, 0.02); close(OLD / floor, 38, 0.02)   # plan.md:275 "38": old N5

# trend bounds (uniform sampling, error of the mean s, span T: slope sigma = sqrt(12) s/T)
nu = 2.020407384335e15
def trend(hz, months):
    return 2 * sqrt(12) * (hz / nu) / (months / 12) / KQ
t4, t7 = trend(280, 4), trend(220, 7)
close(t4, 2.4e-16, 0.02); close(t7, 1.1e-16, 0.02)
close(t4 / N5, 2.3, 0.02); close(t7 / N5, 1.05, 0.02)        # theory.md:155 right
close(2.4e-16 / OLD, 2.9, 0.02); close(1.1e-16 / OLD, 1.3, 0.02)  # plan.md:262: old N5
close(3.3e-16 / N5, 3.2, 0.02)
close(4 * (t4 / N5)**(2/3), 7.0, 0.02)             # "7 months"; the "13 months" end is not reproduced
close((1.8e-19 + 2 * 2.5e-19), 6.8e-19, 0.01); close(3.2e-18 / 6.8e-19, 4.7, 0.02)

# plan.md:346 window in Th/Sr ratio drift; theory.md:161: lower edge saturates N5, upper edge 0.18 N5
lo, hi = 0.18 * N5 * KQ, N5 * KQ
close(lo, 2.2e-13); close(hi, 1.24e-12)
close(1.0e-12 / KQ, OLD, 0.01)                     # plan's top is the old bound
trend_ratio = 3.3e-16 * KQ
close(trend_ratio / 1.0e-12, 3.9, 0.02)
close(trend_ratio / hi, 3.2)

# R439/R440 consistency
close(4e-9 / 1.8e9, 2.2e-18, 0.02); close(N5 / 2.2e-18, 47, 0.02)
assert abs(2*sqrt(2)*1.1e-13 / (N5 * KQ) - 0.25) < 0.01   # not "about 2 years" at 1.1e-13
close(2*sqrt(2)*1e-12 / (N5 * KQ), 2.3, 0.02)

print("PASS R444")
