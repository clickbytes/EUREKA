"""Exact finite-duration bound for R164 arm 3."""
import sympy as s

t, T, R, c, W, J = s.symbols('t T R c W J', positive=True)
z = 2*t/T-1
P3 = (5*z**3-3*z)/2  # Legendre cubic: annihilates time polynomials <=2

# Orthogonality and cubic response.
for k in range(3):
    assert s.simplify(s.integrate(P3*t**k, (t,0,T))) == 0
moment3 = s.simplify(s.integrate(P3*t**3, (t,0,T)))
assert moment3 == T**4/s.Integer(140)

# If the fourth Taylor coefficient C4=A''''(0)/24 is J/8 throughout,
# the source moment G4 has third derivative 3 J c^4 and cubic coefficient
# J c^4/2; lower-degree integration constants vanish against P3.
source_poly = J*c**4*t**3/s.Integer(2)
left = s.simplify(s.integrate(P3*source_poly, (t,0,T)))
assert left == J*c**4*T**4/s.Integer(280)

# Exact total variation and L1 norm of the witness on [0,T].
zv = s.symbols('zv', real=True)
Pz = (5*zv**3-3*zv)/2
Pzprime = s.diff(Pz,zv)
a = 1/s.sqrt(5)
var = s.simplify(s.integrate(-Pzprime,(zv,-a,a))
                 + s.integrate(Pzprime,(zv,-1,-a))
                 + s.integrate(Pzprime,(zv,a,1)))
root = s.sqrt(s.Rational(3,5))
l1z = s.simplify(s.integrate(-Pz,(zv,0,root)) + s.integrate(Pz,(zv,root,1)))
l1 = T*l1z
assert s.simplify(var-(2+4/s.sqrt(5))) == 0
assert s.simplify(l1-13*T/s.Integer(40)) == 0

# DEC gives |U4|<=W R^4 and |F3|<=W R^3/4. Integrating
# G4=U4' - 4c F3 against P3 yields this exact outer bound.
outer = W*(R**4*(4+4/s.sqrt(5)) + s.Rational(13,40)*c*T*R**3)
Jmax = s.simplify(280*outer/(c**4*T**4))
print('PASS cubic-time annihilation, source-moment coefficient, and |J| bound:', Jmax)
