"""Analytical witnesses for the conditional quadratic clock test."""
from math import sin, hypot
import sympy as s

p, r, H, offset = s.symbols('p r H offset', real=True)
g, w = s.symbols('g w', positive=True)
y = offset + g*p**2/2


def dt(expr):
    return s.diff(expr, p)*r - s.diff(expr, r)*(3*H*r + w**2*p)


v = dt(y)
a = dt(v)
b = s.expand(a + 3*H*v)
n = g*(r**2+w**2*p**2)
assert v == g*p*r and b == s.expand(g*(r**2-w**2*p**2))
assert s.expand(b**2 + (2*w*v)**2 - n**2) == 0
assert s.simplify((n-b)/(4*w**2) - (y-offset)) == 0
assert s.simplify((n+b)/2 - g*r**2) == 0
assert a.subs(p, 0) == g*r**2 and a.subs(r, 0) == -g*w**2*p**2
assert n.subs({p:0, r:0}) == 0
assert n.subs({w:0, r:0, p:1}) == 0
print('PASS I1-I3')

theta, z = s.symbols('theta z', real=True)
U = s.symbols('U', positive=True)


def read(t):
    return offset + U*(1+s.cos(2*t))/2


odd = read(theta+z) - read(theta-z)
even = read(theta+z) + read(theta-z) - 2*read(theta)
assert s.trigsimp(odd + U*s.sin(2*theta)*s.sin(2*z)) == 0
assert s.trigsimp(even + 2*U*s.cos(2*theta)*s.sin(z)**2) == 0
assert s.trigsimp((U*s.sin(2*theta))**2+(U*s.cos(2*theta))**2-U**2) == 0
for step in [s.pi, s.pi/2]:
    for diff in (odd, even):
        assert s.simplify(diff.subs({theta:s.pi/4, z:step})) == 0
assert s.limit(s.sin(2*z)/z, z, 0) == 2
assert s.limit(2*s.sin(z)**2/z**2, z, 0) == 2

H0 = 67.4/977.8e9
N = 6*H0**2*.315*.0085
T = 10
print('I4 N /yr^2, N*T / N5, leading node change', N, N*T/1.04e-16, N*T*T/2)
for mass in [7.4e-30, 5.08e-29]:
    omega = mass*3.15576e7/6.582119569e-16
    step = omega*T
    amplitude = N/(2*omega**2)
    change = amplitude*sin(step)**2
    assert 0 < change <= N*T*T/2
    assert abs(change/(N*T*T/2)-1) < 3e-10
    print('I5 eV, rad/yr, U, node change, odd/even inverse factors',
          mass, omega, amplitude, change, 1/sin(2*step), .5/sin(step)**2)
print('PASS R511')
