"""R309: exact arithmetic of the conversions to ln(v/Lambda). Replay: .venv/bin/python -B experiments/R309/check.py"""
from fractions import Fraction as F
fp = F(48, 1000)          # STO bridges.md N5; strange-quark share not treated separately (open)
mu = 1 - fp               # |d ln(m_p/m_e) / d ln(v/Lambda)|
kCs = F(2, 1000)          # Dinh et al. 2009, quoted through R302 review (not reopened)
kgp = F(-100, 1000)       # Flambaum-Tedesco, 1H column, kappa_q + kappa_s = -0.087 - 0.013
def near(a, b, tol=F(3, 100)): assert abs(F(a) - b) <= tol * abs(b), (float(a), float(b))
def two_sigma(c, s): return abs(c) + 2 * s
E = lambda s: F(s)

# F01 Oklo: |dX/X| over 1.8 Gyr, alpha fixed, X = m_q/Lambda, Yukawas fixed
FW, FM, age = E('4e-9'), E('2e-9'), E('1.8e9')
near(FW / age, E('2.2e-18')); near(FM / age, E('1.1e-18'))
near(E('0.02') / E('10e6'), FM)                 # |dE_r| < 0.02 eV over 10 MeV
N5_drift, N5_qso = E('8.4e-17'), E('5.3e-6')
near(N5_drift / (FW / age), E('37.8')); near(N5_drift / (FM / age), E('75.6'))

# F02 Sun: amplitude e*GM/(a c^2); inputs are standard values from memory
GM, au, c, ecc = E('1.32712e20'), E('1.495979e11'), 299792458, E('0.016709')
dU = ecc * GM / (au * c**2)
near(dU, E('1.65e-10'), F(1, 200))
dln = E('2.5e-12') * dU                          # N2 ceiling on the amplitude of ln(v/Lambda)
near(dln, E('4.1e-22'), F(2, 100))
near((mu + kCs) * dln, E('3.9e-22'))             # optical / Cs
KqTh, KaTh = E('-1.19e4'), E('-0.82e4')          # arXiv:2112.13195
near(F('1.45') * (KaTh - 1), KqTh, F(1, 100))
near(abs(KqTh - 1) * dln, E('4.9e-18'))          # Th-229 / Sr, Sr follows m_e
near(two_sigma(E('-0.8e-6'), E('1.4e-6')) / (mu + kCs), E('3.8e-6'))      # McGrew beta_YbCs
near(two_sigma(E('-1.9e-7'), E('9.4e-7')) / mu, E('2.2e-6'))              # McGrew k_mu
near(two_sigma(E('7e-8'), E('45e-8')) / mu, E('1.02e-6'))                 # Lange, as STO
near(E('1.02e-6') / E('2.5e-12'), E('4.1e5'))                             # STO L9

# F04 distant gas
near(E('5e-6') / mu, E('5.3e-6'))                                         # Ubachs H2, 3 sigma
near(E('4e-7') / mu, E('4.2e-7'))                                         # Kanekar, 2 sigma
near(E('3.6e-7') / mu, E('3.8e-7'))                                       # Muller, 3 sigma
bag = two_sigma(E('-1.0e-7'), F(128, 100) * E('1e-7'))                    # 0.8 and 1.0 in quadrature
near(F(128, 100)**2, F('0.8')**2 + 1, F(1, 500))
near(bag / mu, E('3.7e-7'))
x2 = two_sigma(E('-0.1e-6'), E('1.3e-6'))                                 # Rahmani x = gp alpha^2/mu
near(x2 / (mu + kgp), E('3.17e-6'), F(1, 100))
near(N5_qso / (E('3.8e-7')), E('14'), F(2, 100))

# Strange-quark share: 1 - fp = 0.89 to 0.91
for m in (F(89, 100), F(91, 100)):
    near(E('4e-7') / m, E('4.45e-7'), F(2, 100))
    near(E('5e-6') / m, E('5.55e-6'), F(2, 100))
    near(x2 / (m + kgp), E('3.37e-6'), F(2, 100))
    near(two_sigma(E('7e-8'), E('45e-8')) / m, E('1.08e-6'), F(2, 100))
    near((m + kCs) * dln, E('3.7e-22'), F(2, 100))
near((E('0.0796') / E('10e6')), E('0.8e-8'), F(1, 100))     # Oklo second branch
near((E('0.1019') / E('10e6')), E('1.0e-8'), F(2, 100))
near(E('2.4e-20') * ecc, E('4.0e-22'))                       # e times STO N3

# Negative control: leaving out the g-factor (kgp = 0) or flipping its sign must not give the same number
for wrong in (x2 / mu, x2 / (mu - kgp), x2 / (mu + F(-87, 1000))):
    assert abs(wrong - E('3.17e-6')) > F(1, 100) * E('3.17e-6')
print("PASS R309")
