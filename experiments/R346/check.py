"""R346: the STO clock drift bound, two routes. Exact rationals plus one square root per bound.
x = d ln(v/Lambda_QCD)/dt. Rates in 1e-18 per year."""
from fractions import Fraction as F
from math import sqrt

# Lange et al. 2021 (arXiv:2010.06620)
R, sR = F(-31), F(34)                      # d ln(nu_E3/nu_Cs)/dt
a, sa = F(1), F(11, 10)                    # d ln alpha/dt from E3/E2
mu_pub, smu = F(-8), F(36)                 # d ln(m_p/m_e)/dt, printed
Q, sQ = F(14), F(9)                        # kappa_q(Cs) d ln Xq/dt, from Guena et al.
# Sensitivities: E3 -5.95 and Cs 2.83 (Godun et al. 1407.0164)
dK = F(-595, 100) - F(283, 100)
kap = F(9, 1000) - F(7, 1000)              # Cs: moment 0.009, radius -0.007 (Dinh et al.)
sig = F(37, 1000) + F(11, 1000)            # light + strange part of m_p (Flambaum-Tedesco)
C = 1 - sig + kap
assert dK == F(-878, 100) and kap == F(2, 1000) and sig == F(48, 1000) and C == F(954, 1000)

def bound(c, s, coef):
    return (float(abs(c)) + 2 * float(s)) / float(coef)

# Exact identity behind both routes: R = dK*a + mu - kap*xq, mu = -(1-sig)x, xq = x
x, al = F(17, 3), F(5, 7)
assert dK*al + (-(1 - sig)*x) - kap*x == dK*al - C*x

# The published mu is rebuilt from the ratio: mu = R - dK*a + Q
mu_re = R - dK*a + Q
assert abs(mu_re - mu_pub) < F(1, 2)
assert abs(sqrt(float(sR**2 + (dK*sa)**2 + sQ**2)) - float(smu)) < 0.6

# Route A: the frequency ratio itself
A_fix = bound(R, sR, C)                                        # alpha held fixed
A_dat = bound(R - dK*a, sqrt(float(sR**2 + (dK*sa)**2)), C)    # alpha taken from E3/E2
# Route B: the printed mu, external quark term taken out again
cB_dat = mu_pub - Q
sB_dat = sqrt(float(smu**2 - sQ**2))
cB_fix = cB_dat + dK*a
sB_fix = sqrt(float(smu**2 - sQ**2 - (dK*sa)**2))
B_dat, B_fix = bound(cB_dat, sB_dat, C), bound(cB_fix, sB_fix, C)
assert abs(B_fix/A_fix - 1) < 0.015 and abs(B_dat/A_dat - 1) < 0.015   # equal up to printed rounding
assert round(A_fix) == 104 and round(A_dat) == 97

# N5 as printed
assert round(bound(mu_pub, smu, 1 - sig)) == 84

# Negative control: route B without removing the external quark term does not give the ratio back
assert abs((mu_pub + dK*a) - R) > 10

# The external term: Rb/Cs, d ln = -0.49 a - 0.021 xq (Guena et al.), alpha = -20 (Huntemann et al.)
xq = (F(-136) - F(-49, 100)*F(-20)) / F(-21, 1000)
assert round(float(kap*xq)) == 14 and round(float(kap*F(91)/F(21, 1000))) == 9
assert 60 < float(xq)/A_fix < 70                               # 67 times the clock bound

# Rb/Cs used honestly (xq = x) has almost no weight
w1, w2 = (C/sR)**2, (F(21, 1000)/91)**2
assert w2/(w1 + w2) < F(1, 1000)

# Spread from the Cs nuclear coefficient and from sigma
ks = {"Flambaum-Dzuba 2008 total": F(-16, 1000), "Dinh 2009": F(2, 1000),
      "moment only": F(9, 1000), "FT06 method B": F(44, 1000), "FT06 method A": F(127, 1000)}
sp = {n: bound(R, sR, 1 - sig + k) for n, k in ks.items()}
assert round(sp["Flambaum-Dzuba 2008 total"]) == 106 and round(sp["moment only"]) == 103
assert round(sp["FT06 method A"]) == 92
assert round(bound(R, sR, 1 - F(9, 100) + kap)) == 109

# Review: the removed term is smaller than the bound; the drift it rests on is larger
assert 7 < A_fix/14 < 8 and kap*xq < A_fix < xq
# Share of the change from N5: quark term about two thirds, alpha term about one third
n5 = bound(mu_pub, smu, 1 - sig)
assert 0.6 < (A_dat - n5)/(A_fix - n5) < 0.7
# Other published optical/Cs drifts give weaker bounds (Schwarz 2020, McGrew 2019)
assert round(bound(F(-42), F(33), C)) == 113 and round(bound(F(-49), F(36), C)) == 127
# Dependent STO numbers
g = A_fix / n5
assert round(g, 2) == 1.23 and round(3/g, 1) == 2.4 and round(38*g) == 47
assert [round(240/A_fix, 1), round(110/A_fix, 2), round(330/A_fix, 1)] == [2.3, 1.06, 3.2]
assert round(1.9*g, 1) == 2.3 and abs(9.3/g - 7.4) < 0.2

print("route A: alpha fixed %.1f, alpha from data %.1f (1e-18/yr)" % (A_fix, A_dat))
print("route B: alpha fixed %.1f, alpha from data %.1f" % (B_fix, B_dat))
for n, v in sp.items():
    print("  %-28s %.1f" % (n, v))
print("PASS R346")
