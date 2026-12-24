"""R291/F05 exact arithmetic on the quoted experiment."""
from sympy import Rational, symbols, solve
R = symbols('R')
F = (2*R+1)/(2*R+2)
assert F == R/(R+1) + Rational(1, 2)/(R+1) or (F - (R/(R+1) + Rational(1, 2)/(R+1))).simplify() == 0
assert F.subs(R, 2) == Rational(5, 6)
assert F.subs(R, 1) == Rational(3, 4)   # control: no stimulation
bound, s = Rational(5, 6), Rational(1, 100)
vals = [Rational(81, 100), Rational(80, 100), Rational(81, 100)]
assert all(2 < (bound-x)/s < 4 for x in vals)
assert solve(F - Rational(81, 100), R)[0] < 2
print("F05 PASS")
