"""F05: Josephson phase. Exact checks."""
from sympy import symbols, Function, diff, simplify, sin, pi, I, exp, Matrix

t, x, hb, q, mu1, mu2 = symbols('t x hbar q mu1 mu2')
phi1, phi2, intA = Function('phi1')(t), Function('phi2')(t), Function('a')(t)
th1t = -(mu1 + q*phi1)/hb
th2t = -(mu2 + q*phi2)/hb
gdot = th2t - th1t - q/hb*diff(intA, t)
V = -(phi2 - phi1) - diff(intA, t) - (mu2 - mu1)/q
assert simplify(gdot - q*V/hb) == 0
w = symbols('w', positive=True)
assert simplify(sin(w*(t + 2*pi/w)) - sin(w*t)) == 0
assert simplify(sin(2*w*(t + pi/w)) - sin(2*w*t)) == 0          # second harmonic alone
# pair amplitude between exact eigenstates
EN, EM = symbols('EN EM', real=True)
H = Matrix.diag(EM, EN)
O = Matrix([[0, 1], [0, 0]])
Ot = (I*H*t/hb).exp()*O*(-I*H*t/hb).exp()
assert simplify(Ot[0, 1] - exp(-I*(EN - EM)*t/hb)) == 0
# flux step times frequency per volt is one
h = symbols('h', positive=True); e = symbols('e', positive=True)
assert (h/(2*e))*(2*e/h) == 1
kap = symbols('kappa')
d1, d2 = 0, -kap*q*V
assert simplify(gdot - (d2 - d1)/hb - (1 + kap)*q*V/hb) == 0
print('F05 PASS')
