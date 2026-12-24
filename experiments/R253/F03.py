"""F03: gauge periodicity and the witnesses, exact."""
from sympy import symbols, Rational, sqrt, pi, exp, I, simplify, sin, cos, diff, tanh, Matrix

# charge steps: U is single-valued only for integer Q/q
x, L = symbols('x L', positive=True)
U = lambda r: exp(2*pi*I*r*x/L)
for r in (1, 2, -3):
    assert simplify(U(r).subs(x, L) - U(r).subs(x, 0)) == 0
assert simplify(U(Rational(1, 2)).subs(x, L) - 1) != 0
# irrational second charge: conductance 1 + alpha^2, no common period
a = sqrt(2) - 1
assert (a**2).expand() == 3 - 2*sqrt(2) and (a**2).expand().is_irrational is True
assert (sqrt(2)**2 + 1) == 3                 # irrational alpha alone is not enough
assert simplify(U(a).subs(x, L) - 1) != 0
# two-band data, m = 1
kx, ky = symbols('kx ky', real=True)
d = Matrix([sin(kx), sin(ky), 1 + cos(kx) + cos(ky)])
dd = d.dot(d)
# flat band plus orbital at -1: the lower energy of dhat.sigma is -1 at every k
n = d/sqrt(dd)
sx = Matrix([[0, 1], [1, 0]]); sy = Matrix([[0, -I], [I, 0]]); sz = Matrix([[1, 0], [0, -1]])
H = n[0]*sx + n[1]*sy + n[2]*sz
assert simplify(H*H - Matrix.eye(2)) == Matrix.zeros(2) and simplify(H.trace()) == 0
# metal countermodel: mixed second derivative of E = -|d| is odd in kx
Em = -sqrt(dd)
mix = diff(Em, kx, ky)
assert simplify(mix.subs(kx, -kx) + mix) == 0 and simplify(mix) != 0
nF = n.dot(n.diff(kx).cross(n.diff(ky)))/2
assert simplify(nF.subs({kx: 0, ky: 0})) == Rational(1, 18)
# thermal 1x1 torus: persistent current is -kT d ln Z, weight tanh
b, g = symbols('beta g', positive=True)
w_lo = exp(b*g)/(exp(b*g) + exp(-b*g))
assert simplify((2*w_lo - 1 - tanh(b*g)).rewrite(exp)) == 0
Z = exp(b*g) + exp(-b*g)
assert simplify((diff(Z, g)/(b*Z) - tanh(b*g)).rewrite(exp)) == 0
assert tanh(0) == 0
print('F03 PASS')
