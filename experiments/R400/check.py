"""R400 exact parity and gain controls, with a conditional one-orientation conversion."""
from sympy import symbols, simplify, Matrix, Rational, atanh, log

eta, b, d, g, offset, drift = symbols("eta b d g offset drift", real=True)
plus = g-b*eta
minus = g+b*eta
assert simplify((minus-plus)/(2*eta)-b) == 0
assert simplify((minus+plus)/2-g) == 0
assert (plus.subs(b,b+d).subs(g,g+d*eta)-plus).expand() == 0
assert (minus.subs(b,b+d).subs(g,g-d*eta)-minus).expand() == 0
X = Matrix([[1,-eta],[1,eta]])
assert X.det() == 2*eta
readings = Matrix([plus+offset-drift, minus+offset, plus+offset+drift])
assert simplify((Matrix([Rational(-1,2),1,Rational(-1,2)]).dot(readings))/(2*eta)-b) == 0
rapidity = atanh(Rational(338,1000))
epsilon = Rational(15,10**10)
uncertainty = Rational(23,10**10)
estimate = -log(1+epsilon)/rapidity
error = uncertainty/((1+epsilon)*rapidity)
print("Illustrative single-direction b and propagated uncertainty", estimate.evalf(6), error.evalf(6))
print("PASS R400 reversal, degenerate gains, drift removal and zero-speed rank")
