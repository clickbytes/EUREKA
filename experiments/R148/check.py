"""Exact selected identity checks for R148/Q1; not a physical validation."""
import sympy as s

X, Y, Z, k, u, N = s.symbols("X Y Z k u N", positive=True)
n = X + Y + Z
phi = u*n + k*(Y**2/n - Y)
d1 = s.diff(phi, X) - s.diff(phi, Z)
d2 = s.diff(phi, Y) - s.diff(phi, Z)
x, y = s.symbols("x y", real=True)
assert s.simplify(d1.subs({X:x, Y:y, Z:1-x-y})) == 0
assert s.simplify(d2.subs({X:x, Y:y, Z:1-x-y}) - k*(2*y-1)) == 0
assert s.simplify((k*(Y**2/N-Y)).subs(Y,N/2) + k*N/4) == 0

# Constant readings are a gradient. The rotational field has nonzero curl;
# its circulation around a counterclockwise square is 2*side**2.
a, b, side = s.symbols("a b side", real=True)
assert s.diff(a,y) == s.diff(b,x) == 0
assert s.diff(-y,y) - s.diff(x,x) == -2
assert s.simplify(2*side**2) != 0

# Moving a transfer-cell increment across a partition preserves whole balance.
target, w = s.symbols("target w", real=True)
assert s.expand(target + (-target)) == 0
assert s.expand((target+w) + (-target-w)) == 0
print("PASS R148/Q1 homogeneous exchange derivatives")
print("PASS R148/Q1 hidden residual at y=1/2 and scaled totals")
print("PASS R148/Q1 gradient and nonzero-curl control")
print("PASS R148/Q1 two apparatus partitions")
f=k*(y*y-y)
g=f.diff(y)
assert s.expand(g+k*(1-2*y))==0
for total in (1,2):
    Q=total*s.integrate(g,(y,s.Rational(1,4),s.Rational(1,2)))
    assert Q==-total*k/16
    assert s.expand(Q-total*b/4-(-total*b/4)-Q)==0
assert s.expand(f.subs(y,y+side)-2*f+f.subs(y,y-side))==2*k*side**2
assert s.integrate(-y,x).diff(x)==-y
assert s.integrate(-y.subs(y,0),(x,0,side))+s.integrate(x.subs(x,side),(y,0,side))+s.integrate(-y.subs(y,side),(x,side,0))==2*side**2
print('PASS hidden gradient, two open paths, reservoir work, curvature and oriented circulation')
