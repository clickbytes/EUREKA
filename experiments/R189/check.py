"""R189. Exact checks for equilibrated radiation receiver endpoints."""

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


def require(condition):
    if not condition:
        raise AssertionError("failed exact comparison")


R, A, W0, A0, a, kappa = sp.symbols("R A W0 A0 alpha kappa", positive=True)
# Use 0 < a <= 1 throughout. Kappa is the radiation constant in SI units.
area = 4*sp.pi*R**2
volume = area*R/3
wall = W0*(A/A0)**a
sigma = wall.diff(A)
W = wall.subs(A, area)
U = 2*a*W
E = W+U
theta = (U/(kappa*volume))**sp.Rational(1, 4)
S = 4*U/(3*theta)

# F01. A balanced endpoint obeys p=2 sigma/R. Perturb adiabatically at
# fixed radiation entropy before evaluating the stiffness at equilibrium.
equal(A*sigma/wall, a)
equal(U/(3*volume), 2*sigma.subs(A, area)/R)
equal(E, (1+2*a)*W)
equal(R*E.diff(R)/E, 2*a)
equal(R*theta.diff(R)/theta, (2*a-3)/4)
equal(R*S.diff(R)/S, 3*(2*a+1)/4)
y = sp.symbols("y", positive=True)
adiabat = U/y+W*y**(2*a)
equal(adiabat.diff(y).subs(y, 1), 0)
equal(adiabat.diff(y, 2).subs(y, 1), U*(2*a+1))

# F02. g=E1/E0. Only U1-U0 contributes directly to radiation.
g, Q, E0 = sp.symbols("g Q E0", positive=True)
radius_ratio = g**(1/(2*a))
temp_ratio = g**((2*a-3)/(8*a))
entropy_ratio = g**(3*(2*a+1)/(8*a))
equal(radius_ratio**(2*a), g)
equal(radius_ratio**3*temp_ratio**4, g)
equal(entropy_ratio*temp_ratio, g)
equal(2*a*(E0+Q)/(1+2*a)-2*a*E0/(1+2*a), Q*2*a/(1+2*a))
equal(Q*2*a/(1+2*a)+Q/(1+2*a), Q)

# F03. The material and temperature vary along an equilibrium family.
equal(theta*S.diff(R), E.diff(R))
equal(U.diff(R)+U*volume.diff(R)/(3*volume), E.diff(R))
Ceq = E.diff(R)/theta.diff(R)
Cr = 4*U/theta
equal(Ceq, 8*a*E/((2*a-3)*theta))
equal(Ceq/Cr, -(2*a+1)/(3-2*a))
b = sp.symbols("b", nonnegative=True)  # Cb/Cr
threshold = (2*a+1)/(3-2*a)  # -Ceq/Cr as proved above
stiffness_factor = 2*a-3+4/(1+b)
equal(stiffness_factor, (3-2*a)*(threshold-b)/(1+b))
equal(stiffness_factor.subs(b, threshold), 0)
equal((Ceq/Cr).subs(a, 1), -3)
# R185 marginal rigid photon bath, constant tension. A cubic leading
# term precludes a strict radial extremum in this particular case.
potential = 4*(4/(y**3+3))**sp.Rational(1, 3)+y**2/2
for order, value in [(1, 0), (2, 0), (3, sp.Rational(9, 4))]:
    equal(potential.diff(y, order).subs(y, 1), value)

# F04. Donor initially at rest. The two shells are evaluated in the
# common initial frame. Packet energy w is distinct from wall energy W.
donor, initial, loss = map(sp.Integer, (5, 4, 1))
for r, w, gain_ratio in [
        (0, sp.S.One, sp.Rational(5, 4)),
        (1, sp.Rational(9, 10), sp.sqrt(sp.Rational(29, 20)))]:
    final = initial*gain_ratio
    equal((donor-w)**2-(r*w)**2, (donor-loss)**2)
    equal((initial+w)**2-(r*w)**2, final**2)
    equal(donor-w-(donor-loss)+initial+w-final, loss-(final-initial))
    example = {a: 1, g: gain_ratio}
    equal(radius_ratio.subs(example)**2, gain_ratio)
    equal(temp_ratio.subs(example)**8, 1/gain_ratio)
    equal(entropy_ratio.subs(example)**8, gain_ratio**9)
    require(temp_ratio.subs(example) < 1 < entropy_ratio.subs(example))
equal((initial*sp.Rational(5, 4)-initial)*sp.Rational(2, 3), sp.Rational(2, 3))
# Internal redistribution with unchanged total E gives the same endpoint.
equal(radius_ratio.subs(g, 1), 1)
equal(temp_ratio.subs(g, 1), 1)

# F05. An immobile wall changes the admissible equilibria. At fixed volume
# radiation absorbs Q and the temperature increases, e.g. Q=1 and U0=8/3.
U0 = sp.Rational(8, 3)
rigid = (1+1/U0)**sp.Rational(1, 4)
equal(rigid**4, sp.Rational(11, 8))
require(rigid > 1)
equal(sp.limit(U/W, a, 0, dir="+"), 0)
equal(sp.limit(Ceq/Cr, a, 0, dir="+"), -sp.Rational(1, 3))
# A passive boost of one endpoint preserves its invariant energy.
beta = sp.symbols("beta", real=True)
equal((E0**2-(beta*E0)**2)/(1-beta**2), E0**2)

# Alternative material in the hand review.
x_alt, J0 = sp.symbols("x_alt J0", positive=True)
wall_alt = J0*(2+x_alt**2)
rad_alt = 2*x_alt*wall_alt.diff(x_alt)
equal(rad_alt, 4*J0*x_alt**2)
equal(wall_alt+rad_alt, J0*(2+5*x_alt**2))
equal((rad_alt/x_alt**sp.Rational(3,2))**sp.Rational(1,4), (4*J0)**sp.Rational(1,4)*x_alt**sp.Rational(1,8))
print("R189 F01–F05: balanced family, heat capacity, bath threshold and transferred endpoints PASS")
