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

# x=2 omega (t-tc) with beta=1/(2 omega tc). Preserve the true dilution denominator.
x = s.symbols('x', real=True)
q = (1/(1+beta*x)**2) * (s.sin(s.pi/4+x/2)**2 + b*s.sin(3*s.pi/4+3*x/2)**2)
q0, q1, q2, q3 = [s.simplify(s.diff(q,x,k).subs(x,0)/s.factorial(k)) for k in range(4)]
q1_expected = s.Rational(1,2)-3*b/s.Integer(2)-beta*(1+b)
assert s.simplify(q1-q1_expected) == 0
assert s.simplify(q1+3*(27*b-1)*d**2/12)==0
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
from fractions import Fraction as F
def branch(pi, half):
    epoch=F(2,3)/F(H)
    w=F(4801,4)*pi/epoch
    B=1/(2*w*epoch)
    U=w*half
    b0=(1-2*B-U**2/2)/(3+2*B-27*U**2/2)
    A0=F(N)/(2*w*w*(1+9*b0))
    M=w*F("6.582119569e-16")/31557600
    assert F("7.4e-30")<M<3*M<F("5.08e-29")
    assert 0<B<=F(1,1000) and 16*B**2<=U<=F(1,100)
    assert F(3,10)<b0<F(7,20)
    assert A0<=F(1,1000)
    return w,B,U,b0,A0,M,A0*U**3/8,U**2/64
print("phase support radius d/20 in x, d/40 in omega*(t-tc)")
print("span yr, omega/yr, beta, d, b, A, mass eV, closed budget, tolerated weight mismatch")
for half in (5,20):
    values=branch(F("3.1415926535897932384626433832795028841971"),half)
    print(2*half,*(format(float(n),'.11g') for n in values))
    # Rational outward checks on the full pi bracket.
    uL=branch(F(314159,100000),half)
    uH=branch(F(314160,100000),half)
    assert uL[2]<uH[2]
    wlo,wmax=uL[0],uH[0]
    bmin,bmax=uH[1],uL[1]
    dmin,dmax=uL[2],uH[2]
    amax=F(N)/(2*wlo*wlo*(1+9*F(3,10)))
    amin=F(N)/(2*wmax*wmax*(1+9*F(7,20)))
    assert 0<amin<amax<F(1,1000)
    assert 16*bmax**2<dmin and dmax<F(1,100)
    assert (F("5e-29") if half==5 else F("3e-27"))<amin*dmin**3/8
    assert amax*dmax**3/8<(F("7e-29") if half==5 else F("4.1e-27"))
U=F(41,20)
assert U/2*(3+F(2,1000)+U*F(1,10**8))/(1-U*F(1,10**5))**2<F(16,5)
assert F(16,5)/64<F(1,16)
assert 2*(F(1,16)+F(1,8))+F(1,16)<F(9,20)
print("PASS BL1-BL5 signed budget, exact dilution, two masses, spans and mismatch")
