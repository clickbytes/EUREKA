"""E-508. Rational certificates for the continuous support and frequency box."""
from fractions import Fraction as F

centers = [F(1), F(2), F(1,2), F(1,4)]
h = F(1,500)
d = F(1,100)
a = [F(x,1000) for x in (42,72,31,31)]
b = [F(x,1000) for x in (43,117,25,25)]
for t, slope, fixed in zip(centers,a,b):
    rad = (t/(t-h))**2-1
    phase = F(22,7)*(d*t+(1+d)*h)
    assert rad+phase < slope
    assert rad+phase/2+t**2/50 < fixed
print("PASS AV1-AV2 all four rational row ceilings, both frequency roles")

C = [[v**2, 0, 0, 1] for v in centers[:2]]
C.extend([[F(1,4),1,0,0],[F(1,16),F(1,2),1,F(1,2)]])
L = [[F(-1,3),F(1,3),0,0],
     [F(1,12),F(-1,12),1,0],
     [F(-11,16),F(3,16),F(-1,2),1],
     [F(4,3),F(-1,3),0,0]]
def dot(x,y):
    return sum(s*t for s,t in zip(x,y))
assert [[dot(row,col) for col in zip(*C)] for row in L] == [
    [int(i==j) for j in range(4)] for i in range(4)]
multiplier = [dot(list(map(abs,r)),a) for r in L[1:]]
fixed = [dot(list(map(abs,r)),b) for r in L[1:]]
assert multiplier == [F(81,2000),F(711,8000),F(2,25)]
assert fixed == [F(23,600),F(89,1000),F(289,3000)]
trace = (F(3,2)+fixed[0]+fixed[2])/(1-multiplier[0]-multiplier[2])
assert trace == F(9808,5277) and trace<2
print("PASS AV3 contrast rows and amplitude control",trace)

x,z,w = [g+2*f for f,g in zip(multiplier,fixed)]
assert x<F(3,25) and w<F(13,50) and z<F(27,100)
margin = (1-F(3,25))*(F(1,2)-F(13,50))-F(27,100)**2
assert margin==F(1383,10000)
print("PASS AV4 strict determinant lower margin",margin)
theta1=[5,4,-2,1]
y=[dot(row,theta1) for row in C]
assert [dot(row,y) for row in L]==theta1 and theta1[1]*theta1[3]==theta1[2]**2
assert dot(L[1], [t*t for t in centers])==0
print("PASS AV5 one-field and offset controls")
# Year scale of the exact example using the same conversion constants as R513.
for mass in (F('7.4e-30'), F('5.08e-29')):
    T = F('6.582119569e-16')/(mass*F('3.15576e7'))
    for approx in (F(314159,100000),F(314160,100000)):
        assert F(2,1000)<2*(F(1,4)-h)
        assert 6_000_000 < 7*approx*T < 65_000_000
    print('AV5 m [eV], center span [yr] lower/upper, full support width [yr] upper',
          float(mass), int(F(7,4)*F(314159,100000)*T), 1+int(F(7,4)*F(314160,100000)*T),
          1+int(2*h*F(314160,100000)*T))
