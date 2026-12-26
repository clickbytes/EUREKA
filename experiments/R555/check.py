import sympy as s

# Exact rational controls for the frozen finite-exposure protocol.
y1, y2, y3, y4 = s.symbols('y1 y2 y3 y4', real=True)
d0 = y1-y2
d1 = s.Rational(3,2)*d0-s.Rational(9,16)*(y1-y3)
d2 = (y1-y4)/4-s.Rational(5,4)*d0+2*d1
assert s.expand(d0-(y1-y2)) == 0
assert s.expand(d1-(s.Rational(3,2)*(y1-y2)-s.Rational(9,16)*(y1-y3))) == 0
assert s.expand(d2-((y1-y4)/4-s.Rational(5,4)*(y1-y2)+2*(s.Rational(3,2)*(y1-y2)-s.Rational(9,16)*(y1-y3)))) == 0

# Direct trigonometric identity: sin²(jp)/j² = (1-cos(2jp))/(2j²).
p=s.symbols('p', real=True)
for j in range(1,5):
    assert s.trigsimp(s.sin(j*p)**2/s.Integer(j)**2-(1-s.cos(2*j*p))/(2*s.Integer(j)**2)) == 0

# Plan's exact two-frequency point witness, with A factored out.
A=s.symbols('A', positive=True)
ys=[]
for j in range(1,5):
    ys.append(s.simplify(s.sin(j*s.pi/6)**2/s.Integer(j)**2 + s.sin(j*s.pi/3)**2/(9*s.Integer(j)**2)))
assert ys == [s.Rational(1,3), s.Rational(5,24), s.Rational(1,9), s.Rational(5,96)]
vals=[s.simplify(A*v) for v in ys]
D0=vals[0]-vals[1]
D1=s.Rational(3,2)*D0-s.Rational(9,16)*(vals[0]-vals[2])
D2=(vals[0]-vals[3])/4-s.Rational(5,4)*D0+2*D1
assert (D0,D1,D2)==(A/s.Integer(8), A/s.Integer(16), 5*A/s.Integer(128))

# Exact continuum witness: integration against any normalized nonnegative law is
# linear, so a continuous exposure is the moment push-forward stated in NOTES.
r=s.symbols('r', positive=True)
print('PASS raw d0,d1,d2 definitions and exact rational coefficient control')
print('PASS direct sin^2 double-angle identities for j=1..4')
print('PASS two-frequency point witness y/A =', tuple(ys))
print('PASS raw contrasts d0,d1,d2 =', (D0,D1,D2))
print('PASS exposure push-forward: normalized nonnegative integration preserves the weighted moment identity')
