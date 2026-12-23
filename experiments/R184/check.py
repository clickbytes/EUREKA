"""R184. Exact checks for a spherical, one-coordinate energy model."""

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


def require(condition):
    if not condition:
        raise AssertionError("failed exact comparison")


R, K, A, U0, A0, W0 = sp.symbols("R K A U0 A0 W0", positive=True)
W = sp.Function("W", positive=True)(A)
sigma = W.diff(A)
area = 4*sp.pi*R**2
volume = area*R/3

# F01. An isolated radiation adiabat. The sign of pressure is outward.
U = K/R
p = U/(3*volume)
equal(U.diff(R), -p*volume.diff(R))
equal((U*R).diff(R), 0)
total = U+W.subs(A, area)
load = p-2*sigma.subs(A, area)/R
equal(total.diff(R), -area*load)
equal(total.diff(R), (2*area*sigma.subs(A, area)-U)/R)

# F02. Eliminate K only after differentiating with the material law fixed.
curvature = W.diff(A, 2)
balance = 2*R*area*sigma.subs(A, area)
stiffness = (3*U+4*A**2*curvature)/R**2
equal(total.diff(R, 2).subs(K, balance),
      stiffness.subs(A, area).subs(K, balance))
equal((-area*load.diff(R)).subs(K, balance),
      stiffness.subs(A, area).subs(K, balance))

# F03. W=A W' at an interior minimum of the nonnegative signed slack.
slack = W-A*sigma
equal(slack.diff(A), -A*curvature)
equal(slack.diff(A, 2), -curvature-A*W.diff(A, 3))
equal(stiffness.subs(curvature, 0), 3*U/R**2)
# Checking only at the reference area misses a violation to the left.
t = sp.symbols("t", real=True)  # A/A0-1
point = U0*(1+t-t**2)/2
equal(point.subs(t, 0), U0/2)
equal(point.diff(t).subs(t, 0)/A0, U0/(2*A0))
equal(point-(1+t)*point.diff(t), U0*t*(2+t)/2)
equal(3*U0+4*point.diff(t, 2), -U0)

# F04. Power law at a reference area A0. Equilibrium requires alpha>0.
alpha = sp.symbols("alpha", real=True)
power = W0*(A/A0)**alpha
equal(A*power.diff(A)/power, alpha)
equal(A**2*power.diff(A, 2)/power, alpha*(alpha-1))
equal((3*U0+4*alpha*(alpha-1)*W0).subs(U0, 2*alpha*W0),
      (1+2*alpha)*2*alpha*W0)
y = sp.symbols("y", positive=True)  # R/R0
energy = U0/y+W0*y**(2*alpha)
equal(energy.diff(y)*y**2, 2*alpha*W0*y**(2*alpha+1)-U0)
positive = sp.symbols("positive", positive=True)
root = (U0/(2*positive*W0))**(1/(2*positive+1))
equal(2*positive*W0*root**(2*positive+1), U0)

# F04 and F05. W/U0 is a function of area through y=sqrt(A/A0).
# For |y-1| <= 1/10 and j=2,3,4 bound the correction to AW'/U0.
lo, hi = sp.Rational(9, 10), sp.Rational(11, 10)
radius = hi-1
for j in (2, 3, 4):
    perturb = (y-1)**j
    correction = hi*j*radius**(j-1)/2
    require(1/(2*hi)-correction > 0)
    require(2-1/lo-radius**j > 1/(2*lo)+correction)
    for sign in (-1, 0, 1):
        wall = 2-1/y+sign*perturb
        work = y*wall.diff(y)/2
        net = wall+1/y
        equal(wall.subs(y, 1), 1)
        equal(work.subs(y, 1), sp.S.Half)
        equal(net.diff(y).subs(y, 1), 0)
        equal(net.diff(y, 2).subs(y, 1), 2*sign if j == 2 else 0)
        equal(net.diff(y, j), sign*sp.factorial(j))
        equal(net-2, sign*perturb)

# Independent area-coordinate controls from review.md. Here x=y^2.
x = sp.symbols("x", positive=True)
for degree in (2, 3):
    law = x/2-(x-1)**degree
    equal(law-x*law.diff(x), (x-1)**(degree-1)*((degree-1)*x+1))
    equal(3+4*law.diff(x, 2).subs(x, 1), -5 if degree == 2 else 3)
radius = sp.Rational(1, 16)
for j in (2, 3, 4):
    error = (1+radius)*j*radius**(j-1)
    require(1/sp.sqrt(1-radius) < sp.Rational(16, 15))
    require(2-sp.Rational(16, 15)-radius**j > sp.Rational(9, 10))
    require(sp.Rational(8, 15)+error < sp.Rational(7, 10))
    require(sp.Rational(8, 17)-error > 0)
    for sign in (-1, 0, 1):
        law = 2-x**(-sp.S.Half)+sign*(x-1)**j
        equal(law.subs(x, 1), 1)
        equal(law.diff(x).subs(x, 1), sp.S.Half)
        equal(3+4*law.diff(x, 2).subs(x, 1), 8*sign if j == 2 else 0)
        equal(x**(-sp.S.Half)+law, 2+sign*(x-1)**j)

print("R184 F01–F05: adiabat, stiffness, saturation, power laws and quartic witnesses PASS")
