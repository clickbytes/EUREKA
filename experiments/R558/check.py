#!/usr/bin/env python3
"""Exact controls for R558's four-reading moment transformation."""
import sympy as s

z, p, r = s.symbols('z p r', real=True)

# Y[j] uses the dimensionless response sin^2(jp)/j^2, ordered j=1..4.
# Direct trigonometric identities are checked independently below.
assert s.trigsimp(s.sin(2*p)**2/4 - (s.sin(p)**2*(1-s.sin(p)**2))) == 0
assert s.trigsimp(s.sin(3*p) - s.sin(p)*(3-4*s.sin(p)**2)) == 0
assert s.trigsimp(s.sin(4*p) - 4*s.sin(p)*s.cos(p)*s.cos(2*p)) == 0
Y = [None, z, z*(1-z), z*(3-4*z)**2/9, z*(1-z)*(1-2*z)**2]
d0 = s.factor(Y[1]-Y[2])
d1 = s.factor(s.Rational(3,2)*d0-s.Rational(9,16)*(Y[1]-Y[3]))
d2 = s.factor((Y[1]-Y[4])/4-s.Rational(5,4)*d0+2*d1)
assert (d0,d1,d2)==(z**2,z**3,z**4), (d0,d1,d2)
# Exact rational controls: one atom; two atoms; boundary and failure cases.
from fractions import Fraction as F
def moments(atoms):
    return tuple(sum((w*x**k for x,w in atoms), F(0)) for k in range(3))
one=moments([(F(1,3),F(2))])
two=moments([(F(1,4),F(2)),(F(3,4),F(1))])
assert one==(F(2),F(2,3),F(2,9))
assert two==(F(3),F(5,4),F(11,16))
# Necessary and sufficient closed-interval tests for (m0,m1,m2).
def feasible(a,b,c):
    return a>=0 and b>=0 and b<=a and c>=0 and c<=b and b*b<=a*c
assert feasible(*one) and feasible(*two)
assert feasible(F(1),F(0),F(0)) # only z=0 in closure; finite-A physical realization is impossible
assert not feasible(F(1),F(1,2),F(1,8)) # variance determinant negative
assert not feasible(F(1),F(3,2),F(2)) # violates z<=1
# Exact two-atom reconstruction witness: nodes 1/4,3/4 and positive masses 2,1.
a,b,c=two
assert a*c-b*b == F(1,2)>0 and b<a and c<b
print('PASS trig identities and d=(m0,m1,m2)')
print('PASS exact one-atom control:', one)
print('PASS exact two-atom control:', two)
print('PASS closed-support inequalities and endpoint/failure controls')

def reconstruct(a,b,c,lo=F(0),hi=F(1)):
    """Finite positive lift. Empty list is the dark record; None is infeasible."""
    if a==0:
        return [] if b==c==0 else None
    if a<0 or b<=0:
        return None
    m=b/a
    var=c/a-m*m
    if not lo<=m<=hi or var<0 or var>(m-lo)*(hi-m):
        return None
    if var==0:
        return [(m,a)]
    x=m-var/(hi-m)
    if x<=0:
        return None
    return [(x,a*(hi-m)/(hi-x)), (hi,a*(m-x)/(hi-x))]

assert reconstruct(F(0),F(0),F(0))==[]
assert reconstruct(F(1),F(0),F(0)) is None
assert reconstruct(F(1),F(1,2),F(1,2)) is None
assert feasible(F(1),F(1,2),F(1,2))
assert reconstruct(*two)==[(F(9,28),F(49,19)), (F(1),F(8,19))]
assert moments(reconstruct(*two))==two
assert reconstruct(*one)==[(F(1,3),F(2))]
assert reconstruct(F(1),F(1),F(1))==[(F(1),F(1))]
assert moments(reconstruct(*two, F(1,4), F(3,4)))==two
assert reconstruct(*two,F(1,3),F(1,2)) is None
assert reconstruct(*one,F(1,3),F(1,3))==[(F(1,3),F(2))]
assert reconstruct(F(1),F(0),F(0),F(0),F(0)) is None
assert reconstruct(*moments([(F(1,4),F(1)),(F(3,4),-F(1,2))])) is None
print('PASS visible support, missing node, two exact lifts, narrow band, signed witness')
