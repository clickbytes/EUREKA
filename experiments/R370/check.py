"""R370 interval ratios, signed radar scale and controls. Use x/s in seconds."""
from sympy import Matrix, Rational, diag, simplify, symbols

a, b, offset, length, gain, sync = symbols("a b h0 L_over_s k e", real=True)
t, u, step = symbols("t u step", real=True)


def forward(t):
    return a*(t+length)/(1-b)+offset


def backward(u):
    return (u-offset)*(1+b)/a+length


X = simplify((forward(t+step)-forward(t))/step)
Y = simplify((backward(u+step)-backward(u))/step)
assert simplify((X*Y-1)/(X*Y+1)-b) == 0
assert simplify(2*X/(1+X*Y)-a) == 0
assert simplify(Matrix([X, Y]).jacobian([b, a]).det()+2/(a*(1-b)**2)) == 0
assert simplify(X.subs(a, gain*a)*Y.subs(a, gain*a)-X*Y) == 0
assert simplify(X/Y-a**2/(1-b**2)) == 0
assert simplify(X*Y).subs(b, 0) == 1
example = {a: Rational(4,5), b: Rational(3,5)}
assert X.subs(example) == Y.subs(example) == 2
assert (X*Y).subs({a: 1, b: Rational(3,5)}) == 4
radar = a/(1-b**2)*Matrix([[1,-b],[-b,1]])
metric = diag(1,-1)
assert simplify(radar.T*metric*radar-X/Y*metric) == Matrix.zeros(2)
new_rate = a/(1+sync*b)
assert simplify(new_rate/(1-b*(1+sync)/(1+sync*b))-X) == 0
assert simplify((1+b*(1-sync)/(1+sync*b))/new_rate-Y) == 0
ray = radar.subs(example)*Matrix([1, Rational(1,2)])
assert ray[1]/ray[0] == -Rational(1,7)
print("PASS R370 intersections, inversion, gain, two charts, resynchronization, second cone")
