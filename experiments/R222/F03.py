"""Exact checks for R222/F03."""
import sympy as sp

K, K1, K2 = sp.symbols('K K1 K2', positive=True)
P, v, J, p, s = sp.symbols('P v J p s', positive=True)
b, b1, b2 = sp.symbols('b b1 b2')
Q1, Q2, A1, A2 = sp.symbols('Q1 Q2 A1 A2', positive=True)
A = sp.Function('A', positive=True)(J)

def zero(e):
    assert sp.simplify(e) == 0, sp.simplify(e)

# model A
B = sp.Function('B')(J)
Q = sp.Function('Q', positive=True)(J)
E = sp.sqrt(Q**2 + P**2/K)
H = B + E
rate = sp.diff(H, J).subs({sp.diff(B, J): b*sp.diff(A, J), sp.diff(Q, J): (1 - b)*sp.diff(A, J)})
zero(rate - sp.diff(A, J)*(b + (1 - b)*Q/E))
vel = sp.diff(H, P)
zero((Q/E)**2 - (1 - K*vel**2))

gv = sp.sqrt(1 - K*v**2)
R = lambda bb, g: bb + (1 - bb)*g
ser = sp.series(R(b1, gv)/R(b2, gv), v, 0, 4).removeO()
zero(ser - (1 + (b1 - b2)*K*v**2/2))
fm = lambda bb, m: R(bb, (1 + P**2/(K*m**2))**sp.Rational(-1, 2))
ser = sp.series(fm(b1, Q1)/fm(b2, Q2), P, 0, 4).removeO()
zero(ser - (1 - P**2/(2*K)*((1 - b1)/Q1**2 - (1 - b2)/Q2**2)))
assert sp.simplify(ser.subs({b1: 0, b2: 0, Q1: 1, Q2: 2, K: 1, P: sp.Rational(1, 2)}) - 1) != 0

# model B
a = sp.symbols('a', positive=True)
EA = sp.sqrt(a**2 + P**2/K)
HB = b*a + (1 - b)*EA
velB = sp.diff(HB, P)
zero(sp.diff(HB, a) - (b + (1 - b)*a/EA))
zero((a/EA)**2 - (1 - K*velB**2/(1 - b)**2))
serB = sp.series(b + (1 - b)*sp.sqrt(1 - K*v**2/(1 - b)**2), v, 0, 4).removeO()
zero(serB - (1 - K*v**2/(2*(1 - b))))
serA = sp.series(R(b, gv), v, 0, 4).removeO()
zero(serA - (1 - (1 - b)*K*v**2/2))
assert sp.simplify(serA - serB) != 0

# model C
ser = sp.series(sp.sqrt(1 - K1*v**2)/sp.sqrt(1 - K2*v**2), v, 0, 4).removeO()
zero(ser - (1 - (K1 - K2)*v**2/2))
ff = lambda k, a_: (1 + P**2/(k*a_**2))**sp.Rational(-1, 2)
ser = sp.series(ff(K1, A1)/ff(K2, A2), P, 0, 4).removeO()
zero(ser - (1 - P**2/2*(1/(K1*A1**2) - 1/(K2*A2**2))))

# P044 comparison: path derivative equals theta rate; coordinate energy does not
x, U0 = sp.symbols('x U0', positive=True)
g = 1/sp.sqrt(1 - K*v**2)
m = U0 + (1 - b)*x
pm = g*m*K*v
Hm = b*x + g*m
zero(sp.diff(Hm - pm*v, x) - (b + (1 - b)/g))
zero(sp.diff(Hm, x) - (b + (1 - b)*g))
print('F03 ok')
