"""Deterministic transfer arithmetic. The sign boxes are held analytical designs."""
from fractions import Fraction as Q
from itertools import product
from sympy import (Matrix, cos, sin, exp, sinh, diff, integrate,
                   simplify, symbols, pi, eye)

r = Q(73,100)
a, b = 12+6*r, 31-18*r
p, z = 22+36*r, 24+28*r
h = 17*r
k = h/10
same = max(a/(p+h), b/(z+k), abs(k*a-h*b)/(k*p+h*z))
opposite = max(a/(p+h), b/(z+k), (k*a+h*b)/(k*p+h*z))
assert (same,opposite) == (Q(17860,45681), Q(9749,24634))
assert same < Q(393,1000) < opposite
assert (a+b)/(p+z) == (43-12*r)/(46+64*r)
print("D2-05 sharp signed widths",same,opposite)
p = 22+31*r
assert (a+b)/(p+z) == (43-12*r)/(46+59*r)
assert (b-a)/(p+z) == (19-24*r)/(46+59*r)
assert 0 < b-a < a < b < 20
print("P188 equal loading and reversed loading", float((b-a)/(p+z)),float((a+b)/(p+z)))

q, R, H = symbols("q R H", positive=True)
assert simplify(integrate(q*H*sinh(q*H),(H,0,R))*3/(R**3*q**2) -
                3*(q*R*sinh(q*R).diff(R)/q-sinh(q*R))/(q*R)**3)==0
assert simplify(-diff(exp(-q*R)/R,R) - (1+q*R)*exp(-q*R)/R**2) == 0
assert 3 > exp(1) and 10 < 3*exp(2)
print("D2-01 exterior shell and exact sign change")
angle, gc, gs = symbols("angle gc gs",real=True)
v = Matrix([-sin(angle), cos(angle)])
operator = (v*v.T*(1+gc*cos(2*angle)+gs*sin(2*angle))).applyfunc(
    lambda element: integrate(element,(angle,0,2*pi))/pi)
assert simplify(operator-eye(2)-Matrix([[-gc,-gs],[-gs,gc]])/2)==Matrix.zeros(2)
print("D1-01 orientation and second harmonic mixing")

# Analytical finite extremum. Enclose inverse cube roots on a single
# high precision rational mesh, with a conservative bound on each derivative.
def chemical(mass, protons):
    low, high = 0,10**18
    while high-low>1:
        pivot=(low+high)//2
        if pivot**3 * mass <= 10**54:
            low=pivot
        else:
            high=pivot
    inv=Q(low,10**18)
    j=protons/mass
    x=1-2*j
    ell=j*(protons-1)*inv
    return [-36*inv,-20*x*x,-Q(14,100)*ell,Q(17,10)*x,Q(55,100)*j,Q(82,100)*j,Q(77,100)*ell]


be,ti,al,au=[chemical(Q(label),charge)
             for label,charge in [('9',4),('47.9',22),('27',13),('197',79)]]
# Each elemental entry in units of 10^-3 errs by at most 80*10^-18.
# Each difference after mixing errs by at most twice that. Over [0,.57],
# a column sum error is below 2e-15, and its magnitude is below 100.
# The resulting determinant error is below 1e-12 in units of 10^-6.
def coefficients(w):
    rows=[[ (1-w[0])*(be[j]-au[j])-(1-w[i])*(body[j]-au[j])
            for j in range(7)] for i,body in [(1,ti),(2,al)]]
    return [[rows[0][i]*rows[1][j]-rows[1][i]*rows[0][j]
             for j in (5,6)] for i in range(5)]


def polynomial(coefficients, signs):
    c0,c1,c2 = 0,0,0
    for i, row in enumerate(coefficients):
        for j,term in enumerate(row,5):
            c0+=term
            c1+=term*(signs[i]+signs[j])
            c2+=term*signs[i]*signs[j]
    return c0,c1,c2


def largest_on_segment(poly, upper):
    c0,c1,c2=poly
    values=[c0,c0+c1*upper+c2*upper**2]
    if c2 < 0 and 0 < c1 < -2*c2*upper:
        values.append(c0-c1*c1/(4*c2))
    return max(values)


lo,hi=Q('.5672696864'),Q('.5672696866')
slack=Q(1,10**12)
count=0
for layers in product([0,Q(1,100)],repeat=3):
    co=coefficients(layers)
    for signs in product([-1,1],repeat=7):
        poly=polynomial(co,signs)
        assert largest_on_segment(poly,lo) < -slack
        count+=1
witness=polynomial(coefficients([0,0,Q(1,100)]),[-1,-1,-1,1,-1,1,-1])
assert witness[0]+witness[1]*hi+witness[2]*hi**2>slack
assert count==1024
print("D6-01 common chemistry sharp collapse in",float(lo),float(hi), "over",count,"extremal polynomials")
