"""Exact controls for fixed uncertain shifts. SI nominal input and output seconds."""
from math import gcd
from sympy import Rational as R, diff, integrate, pi, simplify, sin, sqrt, symbols

a, b, A, B, a0, b0, x, tau = symbols("a b A B a0 b0 x tau", positive=True)
m = (A+B)/(a+b)
assert simplify(a/(a+b)-a0/(a0+b0) - ((a-a0)*b0-(b-b0)*a0)/((a+b)*(a0+b0))) == 0
assert simplify((A-m*a)-(-B+m*b)) == 0
assert simplify(A-m*a - (A-(A+B)*a/(a+b))) == 0
assert simplify(diff(a/(a+b), a)-b/(a+b)**2) == 0
assert simplify(diff(a/(a+b), b)+a/(a+b)**2) == 0

def periodic(t):
    return t + tau*sin(2*pi*t/tau)/(4*pi)


for k in (6765, 10946-6765):
    assert simplify(periodic(x+k*tau)-periodic(x)-k*tau) == 0
assert periodic(tau/4)-tau/4 == tau/(4*pi)
assert R(7, 22)/(4*10946) > R(7, 10**6)

alpha = (sqrt(5)-1)/2
for p, q in [(987,1597), (6765,10946)]:
    assert gcd(p, q) == 1
    assert p*p + p*q - q*q == -1
    assert simplify((alpha-R(p,q))*(alpha+R(p,q)+1)) == R(1,q*q)
    assert alpha > R(1,2) and R(p,q) > R(1,2)

radius = R(1, 10**8)
error = R(1, 10**6)
lower, upper = 1-2*radius, 1+2*radius
assert R(1, 2*10946**2) < radius < error
offset_bound = R(101, 10**10)
assert radius/lower < offset_bound
assert lower <= upper < 2*lower
p, q = 987, 1597
mesh = R(1,q) + 2*(q-1)*(offset_bound + R(1,2*q*q))
budget = (q-1)*(error+offset_bound)+mesh+2*error+upper*2*radius/lower
assert budget < R(291, 100000)
assert 2*sqrt(R(291, 100000)) < R(108,1000)
assert R(108,1000) < upper/2

n, width, rate_error, curvature, displacement = symbols("n width rate_error K E", positive=True)
half_area = integrate(n*(1-2*n*x/width), (x, 0, width/(2*n)))
assert 2*half_area == width/2
optimum = 2*sqrt(displacement/curvature)
estimate = 2*displacement/width + curvature*width/2
assert simplify(diff(estimate, width).subs(width, optimum)) == 0
assert simplify(estimate.subs(width, optimum)-2*sqrt(curvature*displacement)) == 0
print("PASS R398 F01-F05: input uncertainty, rational alias, wrapped drift, finite envelope, rate controls")
