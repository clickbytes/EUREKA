"""E-475. Fractional rates in units of 1e-18 per Julian year."""
from fractions import Fraction as F
import sympy as s
k, A, a, r, rho = s.symbols('k A a r rho', real=True)
alphaK = -s.Rational(695,100)
optical, caesium = alphaK*a, A*a-k*r
assert s.cancel((A*optical/alphaK-caesium)/k-r) == 0
assert abs(F(-68,10)/F(-695,100) - 1) < F(1,20)
assert abs(F(-12,10)/F(-695,100)-F(18,100)) < F(1,100)
assert abs(F(75,10)/F(695,100)-F(11,10)) < F(1,20)
# Reported rounded uncertainties need not divide exactly.
assert abs(F(18,10)/F(695,100)-F(25,100)) < F(1,100)
print('PASS P1–P2 signs and rounded optical input checks')
x, y = s.symbols('x y', positive=True)
var = x*x+y*y-2*x*y*rho
assert s.expand(var.subs(rho, 1)-(x-y)**2) == 0
assert s.expand(var.subs(rho,-1)-(x+y)**2) == 0
for K in [F(954,1000), F(909,1000), F(893,1000)]:
    assert (F(".18")-1)/K == -F(".82")/K
    print('K, fixed-alpha absolute two-error benchmark', float(K), float(99/K))
    for label,mean,sd in [('2021', F(1), F(11,10)), ('2023', F(18,100), F(25,100))]:
        print(label,'maximum additive envelope per |A|', float((mean+2*sd)/K))
# Exact counterexample using endpoint secants in the published date ranges.
t = s.Symbol('t', real=True)
T = s.Rational(1461,4)
f = ((t-57527)/T)**2/2

def secant(start,end):
    return s.factor((f.subs(t,end)-f.subs(t,start))*T/(end-start))


first = secant(55479,58830)
for end in (59081,59900):
    other = secant(57527,end)
    assert other != first
    print('P4 difference of illustrative secants, optical minus Cs', end, other-first)
print('PASS R518')
