"""E-490. Proper time, one dimensionless field coordinate. No trajectory simulation."""
import sympy as s
g, vel, force, H, curvature, source = s.symbols('g vel force H curvature source', real=True)
D = g*vel
P = g**2
B = curvature*vel**2-g*force
Pu = 2*curvature
assert s.cancel(D**2/(2*P)-vel**2/2) == 0


def infer(compensated):
    return s.cancel(-compensated/P + D**2*Pu/(2*P**2))


assert s.cancel(infer(B)-force/g) == 0
assert s.cancel(infer(B+g*source)-(force-source)/g) == 0
acc = -3*H*vel-force
assert s.expand(vel*acc + force*vel + 3*H*vel**2) == 0
print("PASS AE1–AE2 kinetic, inferred potential derivative, source and energy balance")
T = s.Symbol('T', positive=True)
t = s.Symbol('t', real=True)
x = (t/T)**3 - t/T
for sign in [-1,1]:
    assert x.subs(t,sign*T) == 0
    assert x.diff(t).subs(t,sign*T) == 2/T
    assert -x.diff(t,2).subs(t,sign*T) == -6*sign/T**2
print("PASS AE3 conflicting visits with identical state and velocity")
C, m, X, constant = s.symbols("C m X constant", positive=True)
assert s.cancel(infer(B).subs({g:C*X,curvature:C,force:m**2*X})-m**2/C) == 0
assert s.diff(m**2*X**2/2+constant,X) == m**2*X
assert s.expand(B.subs({g:0, curvature:C})) == C*vel**2
assert D.subs(g,0) == 0
transverse = s.Symbol('transverse', real=True)
assert s.cancel((vel**2+transverse**2)/2-D**2/(2*P)) == transverse**2/2
print("PASS AE4–AE5 hidden velocity, offset, node and constant-mass control")
