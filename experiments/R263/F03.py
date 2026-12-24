"""F03: cycle condition, currents, complex balance."""
from fractions import Fraction as Fr
from itertools import product
from math import factorial
import sympy as sp

# Wegscheider: A<->B, B<->C, C<->A
M = sp.Matrix([[-1, 1, 0], [0, -1, 1], [1, 0, -1]])
null = M.T.nullspace()
assert len(null) == 1 and list(null[0]) == [1, 1, 1]

# general ring current
k1, k2, k3, m1, m2, m3 = sp.symbols('k1 k2 k3 m1 m2 m3', positive=True)
a, b, c = sp.symbols('a b c')
eqs = [-(k1+m3)*a + m1*b + k3*c, k1*a - (m1+k2)*b + m2*c, a+b+c-1]
s = sp.solve(eqs, [a, b, c])
J = sp.factor(k1*s[a] - m1*s[b])
D = (k2*k3 + k3*m1 + m1*m2) + (k3*k1 + k1*m2 + m2*m3) + (k1*k2 + k2*m3 + m3*m1)
assert sp.simplify(J - (k1*k2*k3 - m1*m2*m3)/D) == 0
assert sp.simplify(J.subs({k1: 2, k2: 2, k3: 2, m1: 1, m2: 1, m3: 1})) == sp.Rational(1, 3)

# ring: multinomial with equal shares is stationary (3 molecules)
n = 3
states = [s for s in product(range(n+1), repeat=3) if sum(s) == n]
P = {s: Fr(factorial(n), factorial(s[0])*factorial(s[1])*factorial(s[2])*3**n) for s in states}
flow = {s: Fr(0) for s in states}
for s in states:
    for i in range(3):
        for j, rate in (((i+1) % 3, 2), ((i-1) % 3, 1)):
            if s[i]:
                t = list(s); t[i] -= 1; t[j] += 1
                q = P[s]*rate*s[i]; flow[s] -= q; flow[tuple(t)] += q
assert all(v == 0 for v in flow.values())
assert P[(2, 1, 0)]*2*2 != P[(1, 2, 0)]*1*2      # no detailed balance

# two channels: summed rates reversible, channels not
assert (2+1, 1+2) == (3, 3) and Fr(1, 2)*2 - Fr(1, 2)*1 != 0

# driven network: ratio depends on the total
f = lambda a, b: -4*a + b - 2*a**2 + 2*b**2
assert f(Fr(1, 3), Fr(2, 3)) == 0 and f(Fr(1, 16), Fr(3, 16)) == 0
assert Fr(2, 3)/Fr(1, 3) != Fr(3, 16)/Fr(1, 16)
# finite numbers: one molecule gives ratio 4 although K = 1
assert Fr(4, 5)/Fr(1, 5) == 4

# inequality used in the complex-balance proof: the ring at unequal shares
for u in [(1, 2, 3), (5, 1, 1), (2, 2, 7)]:
    Gdot = 0
    for i in range(3):
        for j, rate in (((i+1) % 3, 2), ((i-1) % 3, 1)):
            Gdot += rate*u[i]*sp.log(sp.Rational(u[j], u[i]))
    assert sp.N(Gdot) < 0
# a ratio law without complex balance
a, b = sp.symbols('a b', positive=True)
assert sp.expand((b - a) - a**2 + b**2 - (b - a)*(1 + a + b)) == 0
assert sp.expand((b - a) - (2*a**2 - a*b) + (2*b**2 - a*b) - (b - a)*(1 + 2*a + 2*b)) == 0
assert 2*a**2 - a*a != 0                        # group 2A not balanced at a = b
print("F03 ok")
