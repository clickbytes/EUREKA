"""Exact local controls for the R567 positive two-mode witness."""
import sympy as s

beta, d = s.symbols('beta d', positive=True)
A = s.symbols('A', positive=True)
num = 1 - 2*beta - d**2/s.Integer(2)
den = 3 + 2*beta - 27*d**2/s.Integer(2)
b = num/den
assert s.factor(den*b-num) == 0
assert s.factor(1+b) == s.factor((4-14*d**2)/den)
assert s.Rational(1)-2*s.Rational(1,1000)-s.Rational(1,2)*s.Rational(1,10000) > 0
assert 3-s.Rational(27,2)*s.Rational(1,10000) > 0
assert s.Rational(4)-14*s.Rational(1,10000) > 0

# x=2 omega (t-tc); expansion of the signed two-mode difference.
x = s.symbols('x', real=True)
q = (1/(1+2*beta*x)**2) * (s.sin(s.pi/4+x/2)**2 + b*s.sin(3*s.pi/4+3*x/2)**2)
q0, q1, q2, q3 = [s.simplify(s.diff(q,x,k).subs(x,0)/s.factorial(k)) for k in range(4)]
q1_expected = s.Rational(1,2)-3*b/s.Integer(2)-2*beta*(1+b)
assert s.simplify(q1-q1_expected) == 0

# Physical normalization and exact gates: expose formulas, not sampled data.
H = s.Rational(674,10) / (s.Rational(9778,10)*10**9) # yr^-1, R513 convention
tc = 2/(3*H)
N = 6*H**2*s.Rational(315,1000)*s.Rational(85,10000)
omega_lo = s.Rational(74,10**31)*s.Rational(31557600,1)/s.Rational(6582119569,10**25)
omega_hi = s.Rational(508,10**31)*s.Rational(31557600,1)/s.Rational(6582119569,10**25)
assert tc > 0 and N > 0 and omega_lo > 0 and omega_hi > omega_lo

print('PASS exact b and positive regular branch controls')
print('cubic coefficient q3 =', s.factor(q3))
print('tc_years =', s.N(tc, 12), 'N_per_year2 =', s.N(N, 12))
print('omega endpoints per year =', s.N(omega_lo, 12), s.N(omega_hi, 12))
print('conditional A = N/[2 omega^2(1+9b)]')
print('support radius in x = d/40; per-side budget = A*d^3/8')
