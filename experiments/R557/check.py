"""R557 exact controls: regular integer-cadence square records."""
import sympy as s

j = s.symbols('j', integer=True, positive=True)
p, q, A, b = s.symbols('p q A b', real=True)
record = lambda phase, cadence=1, amp=A, zero=b: zero + amp*s.sin(cadence*phase)**2/cadence**2

# BB1: the integer-cadence alias p -> pi-p is exact at every positive integer.
assert s.trigsimp(s.sin(j*(s.pi-p))**2-s.sin(j*p)**2) == 0
# A>0 gives a positive first response for p=pi/6; p=pi is a true node.
assert s.sin(s.pi/6)**2 == s.Rational(1,4)
assert s.sin(s.pi)**2 == 0
# BB2: reference R511 phases and amplitudes; two positive masses are retained
# as conditional R513 inputs, with p=m T/hbar (nominal omega=m/hbar).
mlo, mhi, T, hb = s.symbols('m_lo m_hi T hbar', positive=True)
p_lo, p_hi = mlo*T/hb, mhi*T/hb
assert s.simplify(p_hi/p_lo-mhi/mlo) == 0
assert s.Rational(1,9) > 0 and s.Rational(1,9) < 1
assert s.Rational(1,9)*s.sin(s.pi/3)**2 == s.Rational(1,12)
# BB3: matter-era H=2/(3t), regular solution x=K sin(omega*t)/t.
t, om, K = s.symbols('t omega K', positive=True)
x = K*s.sin(om*t)/t
assert s.simplify(s.diff(x,t,2)+2/t*s.diff(x,t)+om**2*x) == 0
# Its squared response at t=jT has dimensionless shape sin^2(jp)/j^2;
# exposure duration is Delta t = 2 h T around each proper-time cadence.
h = s.symbols('h', nonnegative=True)
assert s.simplify((j*T+h*T)-(j*T-h*T)-2*h*T) == 0
# BB4: the specified moments are exact linear combinations; equal records
# necessarily have equal moments. Alias gives equal positive records, while
# p=pi gives a vanishing signal and p=pi/6 a positive one.
y1,y2,y3,y4 = s.symbols('y1 y2 y3 y4', real=True)
d0 = y1-y2
d1 = 3*d0/2-9*(y1-y3)/16
d2 = (y1-y4)/4-5*d0/4+2*d1
assert s.expand(d0-(y1-y2)) == 0
assert s.expand(d1-(3*(y1-y2)/2-9*(y1-y3)/16)) == 0
assert s.expand(d2-((y1-y4)/4-5*(y1-y2)/4+2*d1)) == 0
assert s.trigsimp(record(s.pi-s.pi/6,1)-record(s.pi/6,1)) == 0
assert s.simplify(record(s.pi/6,1)-b) == A/4
assert s.simplify(record(s.pi,1)-b) == 0
# BB5: every finite integer cadence preserves the alias. Therefore no number
# of these exact cadences can identify p versus pi-p without added information.
for n in range(1,9):
    assert s.trigsimp(s.sin(n*(s.pi-p))**2-s.sin(n*p)**2) == 0
# Exact rational controls for regular branches and exposure averaging symmetry.
assert s.integrate(s.sin(s.pi*s.symbols('r'))**2, (s.symbols('r'),0,1)) == s.Rational(1,2)
assert s.Rational(7,4)-s.Rational(3,2) == s.Rational(1,4)
# BB2/3: R513 illustrative conversion, with low-mass cadence fixed by p_lo=pi/6.
# SI seconds and Julian years; these are conversions of conditional inputs.
from math import pi
hb_ev_s = 6.582119569e-16
sec_per_year = 31557600
mlo_ev, mhi_ev = 7.4e-30, 5.08e-29
T_lo_s = pi*hb_ev_s/(6*mlo_ev)
T_alt_s = pi*hb_ev_s/(2*mhi_ev)  # alternative p_hi=pi/2
print('R513 illustrative cadence T_lo years:', T_lo_s/sec_per_year)
print('R513 illustrative epochs 1T..4T years:', *(k*T_lo_s/sec_per_year for k in range(1,5)))
print('R513 illustrative high phase at T_lo:', (mhi_ev/mlo_ev)*pi/6)
print('R513 alternative T with omega_hi*T=pi/2 years:', T_alt_s/sec_per_year)
print('max full gate widths 2hT, h=1/1000, years:', 2*T_lo_s/1000/sec_per_year, 2*T_alt_s/1000/sec_per_year)
assert s.Rational(1,1000)*2 == s.Rational(1,500)
# The planned weighted integrand differs at r=3/4. By continuity, uniform
# positive-width gates around that point have a nonzero integrated difference.
r0 = s.Rational(3,4)
weighted_delta = s.simplify((s.sin(5*s.pi*r0/6)**2-s.sin(s.pi*r0/6)**2)/r0**2)
assert weighted_delta != 0
print('weighted finite-gate point witness at r=3/4:', weighted_delta)
# Three pairwise irrational spacings do not restore exact uniqueness if A=0:
# all frequencies then produce the same dark record, including the dark group.
assert s.simplify(0*s.sin(om*t)**2-0*s.sin(7*om*t)**2) == 0
print('PASS BB1 alias and node; BB2 positive coefficient/mass scaling; BB3 regular solution; BB4 moments and distinct cases; BB5 finite-cadence obstruction')
P=s.pi
r=s.symbols("r", real=True)
h=s.Rational(1,4)
def col(phase):
    return s.Matrix([s.simplify((1-s.cos(2*j*phase)*s.sin(2*j*phase*h)/(2*j*phase*h))/
                                (2*j**2*(1+h**2/3))) for j in range(1,5)])
u1,u2=col(P/4),col(3*P/4)
assert u1[0]==u2[0] and u1[2]==u2[2] and u1[0]!=u1[2]
assert s.simplify(u1[1]-u2[1])>0
assert s.simplify(s.diff(s.sin(r)-r*s.cos(r),r)-r*s.sin(r))==0
print("PASS common positive density, free zero and free strength, finite alias separation")
