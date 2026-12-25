"""Directed interval ratios for stationary gains on a graph."""
from sympy import symbols, sqrt, Rational, simplify, expand, prod

bi, bj, ai, aj = symbols("bi bj ai aj", real=True)
forward = aj*(1-bi)/(ai*(1-bj))
back = ai*(1+bj)/(aj*(1+bi))
assert simplify(forward*back - (1-bi)*(1+bj)/((1-bj)*(1+bi))) == 0
assert simplify(forward/back - (aj/ai)**2*(1-bi**2)/(1-bj**2)) == 0
velocities = [0, Rational(3,5), Rational(4,5)]
weights = [1/sqrt(1-v**2) for v in velocities]
edges = [(0,1), (1,2), (2,0)]
d = [weights[j]/weights[i] for i,j in edges]
assert d == [Rational(5,4), Rational(4,3), Rational(3,5)]
gains = symbols("k0:3", positive=True)
assert simplify(prod(w*gains[j]/gains[i] for w,(i,j) in zip(d,edges))) == 1
assert prod([2*d[0], *d[1:]]) == 2
x,y = symbols("x y", real=True)
assert expand(x**3+y**3-(x+y)**3 + 3*x*y*(x+y)) == 0
print("PASS R374 slopes, arbitrary gains, closed path failure control, cubic distortion")
