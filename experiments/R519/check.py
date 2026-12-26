"""E-476. Conditional transfer of the published partial sensitivities."""
from fractions import Fraction as F

E3, Cs, E2 = map(F, ['-5.95','2.83','0.88'])
A = E3-Cs
assert A == F('-8.78') and E3-E2 == F('-6.83')
assert E3-F(1) == F('-6.95') and E3-E2 != F('-6.95')
print('Q1–Q2 A, E3/E2 (Godun), E3/E2 (Lange)', float(A), float(E3-E2), -6.95)
print('All rates in 1e-18/yr. K, case, estimate, sd min, sd max, |estimate|+2 sd_max')
for fp in map(F,['.048','.093','.109']):
    K = 1-fp+F('.002')
    for case, alpha, sd in [('fixed','0','0'),('2021','1','1.1'),('2023','.18','.25')]:
        center = (31+A*F(alpha))/K
        x,y = 34/K, abs(A)*F(sd)/K
        low, high = abs(x-y), x+y
        assert low >= 0 and high >= low
        assert (34**2+(A*F(sd))**2 - 2*A*34*F(sd))/K**2 == high**2
        assert (34**2+(A*F(sd))**2 + 2*A*34*F(sd))/K**2 == low**2
        print(float(K),case,*[round(float(z),6) for z in (center,low,high,abs(center)+2*high)])
        if case == 'fixed':
            assert abs(center)+2*high == 99/K
        else:
            assert abs(center)+2*high > 99/K
        # An uncalibrated extra alpha response trades exactly against an inferred r.
        for extra in (-2,0,1):
            shifted = center + extra*F(alpha)/K
            assert (A+extra)*F(alpha)-K*shifted == -31
print('PASS R519')
