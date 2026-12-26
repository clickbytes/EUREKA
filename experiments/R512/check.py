"""Finite offset-free test. Symbolic factorization and scale examples."""
from math import sin, expm1, sqrt
from sympy import Matrix, symbols, expand, factor, Rational

a, b, x, y = symbols('a b x y', real=True)
assert expand((a*x+b*y)**2 - (a*a*x*x+2*a*b*x*y+b*b*y*y)) == 0
A, B, D = (x*x+y*y)/2, (x*x-y*y)/2, x*y
assert expand(A*A - B*B - D*D) == 0
r, c, s = symbols('r c s', real=True)
# c = cos(theta), s = sin(theta). Multiple angles from Chebyshev polynomials.
cosines = [1, c, 2*c*c-1, 4*c**3-3*c]
sines = [0, s, 2*s*c, s*(4*c*c-1)]
V = Matrix([[1, r**j, r**j*cosines[j], r**j*sines[j]] for j in range(4)])
expected = 2*r**3*(r-1)*(1+r*r-2*r*c)*(1-c)*s
assert factor(V.det() - expected) == 0
assert V.subs({r:1, c:0, s:1}).rank() == 3
assert V.subs({r:Rational(1,2), c:1, s:0})*Matrix([0,1,-1,0]) == Matrix.zeros(4,1)
sample = V.subs({r:Rational(1,2), c:0, s:1})
for coeff, allowed in [([5,0,0,0], True), ([5,5,3,4], True),
                       ([5,1,0,0], False), ([5,-5,3,4], False)]:
    data = sample*Matrix(coeff)
    recovered = sample.inv()*data
    offset, u, v, w = recovered
    assert list(recovered) == coeff
    assert bool(u >= 0 and u**2 == v**2+w**2) == allowed
    print('data', list(data), 'coefficients', coeff, 'compatible', allowed)

H = 67.4/977.8e9
T = 10
for mass in [7.4e-30, 5.08e-29]:
    omega = mass*3.15576e7/6.582119569e-16
    nu = sqrt(omega**2 - (1.5*H)**2)
    theta = 2*nu*T
    delta = expm1(-3*H*T)
    R = 1+delta
    gap = 2*sin(theta/2)**2
    exact = 2*R**3*delta*(delta**2+2*R*gap)*gap*sin(theta)
    leading = -3*H*((3*H)**2+(2*nu)**2)*(2*nu)**3*T**6
    assert abs(exact/leading - 1) < 2e-8
    print('mass, det, leading', mass, exact, leading)
print('PASS R512')
