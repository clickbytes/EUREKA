"""Exact controls for two null labels, straight tracks and missing continuations."""
from sympy import Matrix, Rational, cos, diag, diff, pi, simplify, sin, sqrt, symbols, zeros

A, B, tau, epsilon, a = symbols("A B tau epsilon a", positive=True)
u, v, r, q, p, z = symbols("u v r q p z", real=True)
k = symbols("k", integer=True)
t = (u+v)/2
position = (v-u)/2
assert t-position == u and t+position == v
assert diff(u+tau*(u/tau)**3, u, 2) == 6*u/tau**2

def periodic(w):
    return w + epsilon*tau*sin(2*pi*w/tau)/(2*pi)


assert simplify(periodic(u+k*tau)-periodic(u)-k*tau) == 0
assert simplify(diff(periodic(u), u)-1-epsilon*cos(2*pi*u/tau)) == 0
assert periodic(tau/4)-tau/4 == epsilon*tau/(2*pi)
assert sqrt(2).is_rational is False
assert simplify((2*u+tau).subs(u, u/2)-u) == tau


def T(w):
    return r*w+(1-r)*p


def U(w):
    return q*w+(1-q)*z


assert simplify(T(U(u))-U(T(u))-(1-r)*(1-q)*(p-z)) == 0
assert simplify(T(u+tau)-T(u)-r*tau) == 0
metric = diag(1, -1)
chart = Matrix([[A+B, B-A], [B-A, A+B]])/2
assert simplify(chart.T*metric*chart-A*B*metric) == zeros(2)
assert simplify(chart.det()-A*B) == 0
assert chart.subs({A: 2, B: Rational(1, 2)}) == Matrix([[5, -3], [-3, 5]])/4


def power(w):
    return tau*(w/tau)**3


assert simplify(power(a*u)-a**3*power(u)) == 0
assert diff(power(u), u).subs(u, 0) == 0
bump = epsilon*tau*sin(pi*u/tau)**2/pi
for end in [0, tau]:
    assert bump.subs(u, end) == 0
    assert diff(bump, u).subs(u, end) == 0
assert simplify(diff(bump, u) - epsilon*sin(2*pi*u/tau)) == 0
assert 3*sqrt(2) > 3
assert bump.subs(u, tau/2) == epsilon*tau/pi
print("PASS R378 F01-F05: signal grid, periodic gap, affine generators, scale, crossing, bounded window")
