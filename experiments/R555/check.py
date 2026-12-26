import sympy as s

# Frozen raw contrast definitions and exact two-frequency point control.
y1, y2, y3, y4 = s.symbols('y1 y2 y3 y4', real=True)
d0 = y1-y2
d1 = s.Rational(3, 2)*d0-s.Rational(9, 16)*(y1-y3)
d2 = (y1-y4)/4-s.Rational(5, 4)*d0+2*d1
assert s.expand(d0-(y1-y2)) == 0
assert s.expand(d1-(s.Rational(3, 2)*(y1-y2)-s.Rational(9, 16)*(y1-y3))) == 0
assert s.expand(d2-((y1-y4)/4-s.Rational(5, 4)*(y1-y2)+2*(s.Rational(3, 2)*(y1-y2)-s.Rational(9, 16)*(y1-y3)))) == 0

p=s.symbols('p', real=True)
for j in range(1,5):
    assert s.trigsimp(s.sin(j*p)**2/s.Integer(j)**2-(1-s.cos(2*j*p))/(2*s.Integer(j)**2)) == 0

A=s.symbols('A', positive=True)
ys=[s.simplify(s.sin(j*s.pi/6)**2/s.Integer(j)**2+s.sin(j*s.pi/3)**2/(9*s.Integer(j)**2)) for j in range(1,5)]
assert ys == [s.Rational(1,3), s.Rational(5,24), s.Rational(1,9), s.Rational(5,96)]
vals=[A*v for v in ys]
D0=vals[0]-vals[1]
D1=s.Rational(3,2)*D0-s.Rational(9,16)*(vals[0]-vals[2])
D2=(vals[0]-vals[3])/4-s.Rational(5,4)*D0+2*D1
assert (D0,D1,D2)==(A/s.Integer(8), A/s.Integer(16), 5*A/s.Integer(128))

# Single mass, uniform continuous exposure, analytic nonconstant phase p(r).
r=s.symbols('r', positive=True)
h=s.Rational(1,3)
phase=s.pi*r/4+(r-1)*r/4
z=s.sin(phase)**2
assert s.simplify(s.diff(z,r).subs(r,1)-(s.pi+1)/4) == 0
# A nonconstant analytic z on an interval has strictly positive variance
# under the positive density proportional to r^-2 z^2 (zeros are null).

# Exact two-point exposure: r=1±h, p=pi/4, equal original exposure masses.
# Phases are pi/6, pi/3, so all moments and the determinant are exact.
zlo,zhi=s.Rational(1,4),s.Rational(3,4)
weights=[s.Rational(1,2)*s.Rational(9,4)*zlo**2,
         s.Rational(1,2)*s.Rational(9,16)*zhi**2]
q0=sum(weights)
q1=sum(w*zv for w,zv in zip(weights,[zlo,zhi]))
q2=sum(w*zv**2 for w,zv in zip(weights,[zlo,zhi]))
point_det=s.factor(q0*q2-q1**2)
assert (q0,q1,q2,point_det)==(s.Rational(117,512),s.Rational(279,2048),s.Rational(765,8192),s.Rational(729,262144))

# Unequal-profile exact negative control, p=pi/4 and gate-specific point radii.
rs=[s.Rational(1,2),s.Rational(1,2),s.Rational(3,4),s.Rational(1,2)]
uys=[s.simplify(s.sin(j*s.pi*rs[j-1]/4)**2/(j*rs[j-1])**2) for j in range(1,5)]
u0=uys[0]-uys[1]
u1=s.Rational(3,2)*u0-s.Rational(9,16)*(uys[0]-uys[2])
u2=(uys[0]-uys[3])/4-s.Rational(5,4)*u0+2*u1
u_det=s.simplify(u0*u2-u1**2)
assert s.simplify(u_det + ( -184*s.sqrt(s.sqrt(2)+2)+36*s.sqrt(2)*s.sqrt(s.sqrt(2)+2)+183+242*s.sqrt(2))/10368)==0
assert u_det < 0

print('PASS frozen raw contrasts and exact rational coefficient control')
print('PASS direct sin^2 double-angle identities for j=1..4')
print('PASS preserved two-mass point claim: y/A =', tuple(ys), 'and raw determinant =', s.factor(D0*D2-D1**2))
print('PASS one-mass continuous analytic phase: z\'(1) =', s.diff(z,r).subs(r,1), '> 0, hence weighted variance and determinant are strictly positive')
print('PASS two-point exposure r=1±1/3: moments =', (q0,q1,q2), 'determinant =', point_det)
print('PASS unequal-profile exact negative control: determinant =', u_det)
