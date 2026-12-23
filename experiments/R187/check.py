"""R187. Exact angular support, projection branches and inverse controls."""

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


def require(condition):
    if not condition:
        raise AssertionError("failed exact comparison")


A, mu, t = sp.symbols("A mu t", real=True)
B, rho = sp.symbols("B rho", nonnegative=True)
E, W, U = sp.symbols("E W U", positive=True)
L = sp.sqrt(A**2+B**2)
h = sp.sqrt(1-mu**2)
base = (E+W)**2-E**2+L**2  # U^2=E^2-L^2

# F01. A chord at fixed t in [mu,1] with 0<=rho<=sqrt(1-t^2).
# The axial endpoints are single rays and need no division.
radius = sp.sqrt(1-t**2)
weight = (1+rho/radius)/2
equal(weight*radius-(1-weight)*radius, rho)
equal(t**2+radius**2, 1)
equal(base-(A+W*t)**2-(B+W*rho)**2,
      2*W*(E-A*t-B*rho)+W**2*(1-t**2-rho**2))

# F02. Parallel and antiparallel transverse directions extremize P dot n.
for sign in (-1, 1):
    ray = A*t+sign*B*radius
    equal(ray.diff(t, 2), -sign*B/(1-t**2)**sp.Rational(3, 2))
    equal(base-(A+W*t)**2-(B+sign*W*radius)**2, 2*W*(E-ray))
    equal(A*(sign*A/L)+B*(sign*B/L), sign*L)  # L > 0
    equal((A**2+B**2)-(A*mu+sign*B*h)**2, (A*h-sign*B*mu)**2)

# F03. Ball stop, radial projection, plane disk and rim respectively.
stop = base
sphere = 2*W*(E+L)
plane = 2*W*(E-A*mu)+h**2*W**2+B**2
rim = 2*W*(E-A*mu+B*h)
equal(stop-sphere, (L-W)**2)
equal(stop-plane, (A+mu*W)**2)
equal(plane-rim, (B-W*h)**2)
equal(stop-rim, (A+W*mu)**2+(B-W*h)**2)
equal(rim.subs(mu, -A/L), sphere)  # B nonnegative
equal(rim.subs(mu, 1), 2*W*(E-A))
equal(plane.subs({A: 0, B: 0, mu: 0}), stop.subs({A: 0, B: 0}))

# F04. Solve the plane branch for D>B^2. The other quadratic root is
# negative when h^2>0. Every candidate also needs the branch guard.
D, C, J, H = sp.symbols("D C J H", positive=True)
# C=D-B^2, J=E-A*mu>0 and H=h^2>=0.
inverse = C/(J+sp.sqrt(J**2+H*C))
equal(2*J*inverse+H*inverse**2, C)
equal(inverse.subs(H, 0), C/(2*J))
equal(inverse.diff(C), 1/(2*sp.sqrt(J**2+H*C)))
equal(inverse.subs(C, 0), 0)
equal(plane.diff(W), 2*(E-A*mu)+2*W*h**2)
equal(stop.diff(W), 2*(E+W))
equal(stop.subs(W, sp.sqrt(U**2+D)-E).subs(U, sp.sqrt(E**2-L**2)), D)
for support in (L, -L, A*mu+B*h, A*mu-B*h):
    ray_gain = 2*W*(E-support)
    equal(ray_gain.subs(W, D/(2*(E-support))), D)
    equal(ray_gain.subs(W, 0), 0)

# F05. Independent exact distance calculation. Coordinates are axial and
# transverse. If the ball solution is infeasible the axial constraint binds.
R = sp.Rational
example = {A: 3, B: 4, E: 13}
equal((E**2-L**2).subs(example), 12**2)
for angle, energy, branch, expected in [
        (0, 2, rim, 68), (0, 4, plane, 136), (0, 6, plane, 208), (0, 8, plane, 288),
        (R(3, 5), 2, rim, R(288, 5)), (R(3, 5), 5, plane, 144),
        (R(3, 5), 10, plane, 304), (-R(4, 5), 2, sphere, 72),
        (-R(4, 5), 5, stop, 180), (-R(1, 2), 6, stop, 217),
        (1, 2, rim, 40), (-1, 2, sphere, 72)]:
    w = sp.Integer(energy)
    edge = sp.sqrt(1-angle**2)
    if -3 >= angle*max(5, w):
        distance2 = max(0, 5-w)**2
        require(branch == (stop if w >= 5 else sphere))
    else:
        distance2 = (3+w*angle)**2+max(0, 4-w*edge)**2
        require(branch == (plane if 4 <= w*edge else rim))
    equal((13+w)**2-12**2-distance2, expected)
    equal(branch.subs(example).subs({W: w, mu: angle}), expected)
    if branch == plane:
        equal(inverse.subs({C: expected-16, J: 13-3*angle, H: edge**2}), w)
    elif branch == stop:
        equal(sp.sqrt(12**2+expected)-13, w)
    else:
        equal(expected/(2*(13+(5 if branch == sphere else -3*angle+4*edge))), w)
# Same two transverse rays at t=0, unequal weights cancel initial B=4.
equal(6*(R(5, 6)-R(1, 6)), 4)
# At mu=4/5 the forward direction lies outside the cap, giving support 24/5.
equal((A*mu+B*h).subs(example).subs(mu, R(4, 5)), R(24, 5))
# A plane inverse at mu=0, D=68 gives a positive root below the rim switch.
wrong = inverse.subs({C: 68-16, J: 13, H: 1})
require(0 < wrong < 4)
# Coaxial reduction with A>=0,B=0.
equal(plane.subs(B, 0), 2*W*(E-A*mu)+(1-mu**2)*W**2)
print("R187 F01–F05: angular support, projection, inverse guards and tilted controls PASS")
