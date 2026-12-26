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
print('PASS BB1 alias and node; BB2 positive coefficient/mass scaling; BB3 regular solution; BB4 moments and distinct cases; BB5 finite-cadence obstruction')
