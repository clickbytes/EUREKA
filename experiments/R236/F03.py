"""R236/F03 waves: exact checks."""
from sympy import (Function, Rational, besselj, diff, exp, simplify,
                   sqrt, symbols, pi, N)

r, t, c, g, m, s = symbols("r t c gamma mu s", positive=True)


def descend(F):
    return -diff(F, r)/(2*pi*r)


# interior of the cone
odd = [1/(2*c)]
even = [1/(2*pi*c*sqrt(c**2*t**2-r**2))]
for _ in range(4):
    odd.append(simplify(descend(odd[-1])))
    even.append(simplify(descend(even[-1])))
assert all(F == 0 for F in odd[1:]) and all(F != 0 for F in even)
for D, F in ((2, even[0]), (4, even[1]), (6, even[2])):
    assert simplify(diff(F, t, 2) - c**2*(diff(F, r, 2) + (D-1)/r*diff(F, r))) == 0
# massive: interior not zero
M = symbols("M", positive=True)
G1 = besselj(0, M*sqrt(c**2*t**2-r**2))/(2*c)
G3 = descend(G1)
assert abs(N(G3.subs({M: 1, c: 1, t: 2, r: 1}))) > 1e-3

# shape: residual of A f(t-r/c) in the class
f = Function("f")
for D in range(1, 9):
    p = Rational(D-1, 2)
    A = r**(-p)*exp(-g*r/c)
    u = A*f(t-r/c)
    res = diff(u, t, 2) + 2*g*diff(u, t) + m*u - c**2*(diff(u, r, 2) + (D-1)/r*diff(u, r))
    res = simplify(res/A)
    want = (m-g**2 - c**2*Rational((D-1)*(3-D), 4)/r**2)*f(t-r/c)
    assert simplify(res-want) == 0
assert [D for D in range(1, 9) if (D-1)*(3-D) == 0] == [1, 3]

# D=5 source response: (s/r^3 + s'/(c r^2)) / (8 pi^2 c^2)
h = Function("s")
u3 = h(t-r/c)/(4*pi*c**2*r)
u5 = descend(u3)
assert simplify(u5 - (h(t-r/c)/r**3 + diff(h(t-r/c), t)/(c*r**2))/(8*pi**2*c**2)) == 0
for D, u in ((3, u3), (5, u5)):
    assert simplify(diff(u, t, 2) - c**2*(diff(u, r, 2) + (D-1)/r*diff(u, r))) == 0

# variable coefficient model, D=5
u = r**-2*f(t-r/c)
assert simplify(diff(u, t, 2) - c**2*(diff(u, r, 2) + 4/r*diff(u, r) + 2*u/r**2)) == 0
# negative control: the free D=5 equation is not solved
assert simplify(diff(u, t, 2) - c**2*(diff(u, r, 2) + 4/r*diff(u, r))) != 0
print("PASS R236 F03")
