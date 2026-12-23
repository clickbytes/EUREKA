"""E-142. Exact constrained derivatives and an independent two-root witness."""

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


R, theta, alpha = sp.symbols("R theta alpha", positive=True)
b = sp.symbols("b", nonnegative=True)
A = 4*sp.pi*R**2
V = A*R/3
U = alpha*V*theta**4
p = alpha*theta**4/3
Cr = U.diff(theta)
Sr = 4*alpha*V*theta**3/3
Eb = sp.Function("Eb")(theta)
Sb = sp.Function("Sb")(theta)
S = Sr+Sb
W = sp.Function("W")(A)
sigma = W.diff(R)/A.diff(R)
# Evaluate derivative constraints at one state. No constant b assumption.
dtheta = (-S.diff(R)/S.diff(theta)).subs(Sb.diff(theta), b*Cr/theta)


def constrained(f):
    return sp.simplify((f.diff(R)+f.diff(theta)*dtheta).subs(
        {Sb.diff(theta): b*Cr/theta, Eb.diff(theta): b*Cr}))


equal(constrained(S), 0)
equal(R*constrained(p)/p, -4/(1+b))
equal(constrained(U+Eb+W), A*(2*sigma/R-p))
equal((U-theta*Sr).diff(R), -p*A)
equal(U.diff(R), 3*p*A)

# Treat sigma as an independent function to substitute its local slope.
tension = sp.Function("tension")(R)
m = sp.symbols("m", real=True)
load = A*(2*tension/R-p)
balance = {tension.diff(R): m*p, tension: p*R/2}
stiffness = (R**2*constrained(load)/U).subs(balance, simultaneous=True)
fixed = (R**2*load.diff(R)/U).subs(balance, simultaneous=True)
equal(stiffness, 2*m-1+4/(1+b))
equal(fixed, 2*m-1)
equal(sp.limit(stiffness, b, sp.oo), fixed)
for ratio, expected in [(0, 3), (3, 0), (7, -sp.S.Half)]:
    equal(stiffness.subs({m: 0, b: ratio}), expected)

# Fold via the cubed balance law and two roots at one exact entropy.
z, y, lam = sp.symbols("z y lambda", positive=True)
P = lam*z*(4/(z**3+3))**sp.Rational(4, 3)
energy = z**2/2+4*lam*(4/(z**3+3))**sp.Rational(1, 3)
L = (y+3)**4/(256*y)
equal(energy.diff(z), z*(1-P))
equal(P**3*L.subs(y, z**3), lam**3)
equal(L-1, (y-1)**2*(y**2+14*y+81)/(256*y))
equal(L.diff(y), 3*(y-1)*(y+3)**3/(256*y**2))
left, right = sp.Rational(3, 14), sp.Rational(24, 7)
equal(L.subs(y, left), L.subs(y, right))
if not L.subs(y, left) > 1:
    raise AssertionError("two-root entropy must exceed the threshold")
factor = stiffness.subs({m: 0, b: 3/y})
equal(factor, 3*(y-1)/(y+3))
equal(factor.subs(y, left), -sp.Rational(11, 15))
equal(factor.subs(y, right), sp.Rational(17, 15))
for order, coefficient in [(1, 0), (2, 0), (3, sp.Rational(3, 8))]:
    equal(energy.diff(z, order).subs({z: 1, lam: 1})/sp.factorial(order), coefficient)
print("R202 F04: entropy derivative, matched pressure, thermostat and photon fold PASS")
