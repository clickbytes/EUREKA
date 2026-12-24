"""R315: helium response of v/Lambda as a function of deuteron response k_d."""
from sympy import Rational as Q, log, symbols, solve

k = symbols('k')
# Dent, Stern, Wetterich 2007, Table 1 (He-4) and Table 4
C = {'tau': Q(73, 100), 'me': Q(-71, 100), 'Q': Q(155, 100),
     'mN': Q(-7, 100), 'BD': Q(68, 100)}
GF = 4 * C['tau']
ME = Q(152, 100) * C['tau'] + C['me']
DQ = Q(-104, 10) * C['tau'] + Q(159, 100) * C['Q']
MN = Q(48, 1000) * C['mN']
S0 = GF + ME + DQ + MN
S = S0 + C['BD'] * k
assert abs(float(S0) + 1.81) < 0.005
assert abs(float(S.subs(k, -4)) + 4.53) < 0.005

dln = float(log(Q(2458, 2467)))
sig = float((Q(13, 2458)**2 + Q(2, 2467)**2)**Q(1, 2))
lo, hi = dln - 2 * sig, dln + 2 * sig

def bound(s):
    a, b = sorted((lo / s, hi / s))
    return a, b

def z(s, x):
    return abs(float(s) * x - dln) / sig

def Sk(v):
    return float(S0 + C['BD'] * v)

# published light-quark k_d (name, central, low, high)
K = [('Berengut 2013 NNLO', -0.86, -1.36, -0.41),
     ('Flambaum-Wiringa AV28', -0.75, None, None),
     ('Flambaum-Wiringa AV18+UIX', -1.39, None, None),
     ('Carrillo-Serrano 2012 OBE', -0.912, None, None),
     ('Bedaque et al 2011', 139.57 / (2 * 2.2246) * -0.085, -3.51, -1.82),
     ('Epelbaum et al NLO', -2.8, -4.0, -1.6),
     ('NLO wider errors', -2.9, -4.7, -1.1),
     ('KSW', -7, -13, -1),
     ('Dent et al adopted', -4, -5, -3),
     ('Meyer-Meissner lattice cubic', 0.149 * 139.57 / 2.2246 / 2, None, None),
     ('plus strange -17, light -0.86', -17.86, None, None)]
for name, c, a, b in K:
    s = Sk(c)
    x, y = bound(s)
    print(f'{name:30s} k={c:7.2f} S={s:7.2f} dln(v/L) [{100*x:+.2f},{100*y:+.2f}]% '
          f'z(+1%)={z(s, .01):.1f} z(-1%)={z(s, -.01):.1f}')

# window of k_d in which a shift survives at 2 sigma
for sh in (Q(1, 100), Q(-1, 100)):
    e = sorted(float(solve(S * sh - t, k)[0]) for t in (lo, hi))
    print(f'shift {float(sh):+.2f}: survives 2 sigma for k_d in [{e[0]:.2f},{e[1]:.2f}]')
    assert abs(z(Sk(e[0]), float(sh)) - 2) < 1e-9
    assert abs(z(Sk(e[1]), float(sh)) - 2) < 1e-9

# Berengut 2013 keeps only tau and binding: difference is the direct Q and m_e terms
omitted = Q(159, 100) * C['Q'] + C['me']
berengut_like = Q(-48, 10) * C['tau'] + Q(-56, 100)
assert abs(float(berengut_like) + 4.0) < 0.1
assert abs(float(S.subs(k, Q(-86, 100)) - berengut_like - omitted)) < 0.1
# Fung et al 2021 Table 2 columns
assert Q(29, 10) + Q(4, 10) - Q(59, 10) - 1 == Q(-36, 10)
# other published slopes, per 1 percent
for name, s in (('Meyer-Meissner per ln v', -1.20), ('same per ln(v/L), /0.75', -1.20 / .75),
                ('Fung 2021', -3.6), ('Berengut 2013', -4.0)):
    print(f'{name:28s} S={s:5.2f} z(+1%)={z(s, .01):.1f}')
assert z(-1.20, .01) < 2 < z(-3.6, .01)

# quoted limit: envelope of the Dent sum over every k_d <= -0.41
rng = [bound(Sk(-0.41 - i / 100)) for i in range(1260)]
env = (min(a for a, b in rng), max(b for a, b in rng))
assert -0.0035 < env[0] < -0.0033 and 0.0068 < env[1] < 0.007  # quoted rounded outward
assert 2.6 < z(Sk(0), .01) < 2.8 and z(Sk(-0.41), .01) > 3
assert abs(-Sk(-0.41) - 2.1) < .02 and abs(-Sk(-5) - 5.2) < .02
# Meyer-Meissner gap (inference): deuteron slope, and Dent terms with their Q slope
bd = 0.149 * 139.57 / 2.2246 * 0.625
assert abs(bd - 5.8) < .1 and abs(0.68 * bd - 3.9) < .1
qs = Q(187, 129)
nod = GF + ME + qs / Q(159, 100) * Q(-104, 10) * C['tau'] + qs * C['Q'] + MN
assert abs(float(nod) + 1.35) < .03
# their helium range in ln(v/L), rough factor 0.75
assert abs(-1.4 * .75 + 1.0) < .1 and abs(2.6 * .75 - 2.0) < .1

# negative control: flipping the sign of the m_d-m_u term must break the Table 5 sum
bad = GF + ME - DQ + MN + C['BD'] * -4
assert abs(float(bad) + 4.5) > 1
print('PASS R315')
