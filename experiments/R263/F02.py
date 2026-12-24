"""F02: equilibrium does not fix rates; mass action from encounters."""
from fractions import Fraction as Fr
from math import factorial
import sympy as sp

V, kp, km = 7, Fr(3), Fr(2)
K = kp / km
z = [Fr(V), Fr(V), Fr(V) * K]              # A + B <-> C, z_C/(z_A z_B) = K/V
S = [(6-k, 4-k, k) for k in range(5)]
def w(N):
    out = Fr(1)
    for n, x in zip(N, z):
        out *= x**n / factorial(n)
    return out
def ap(N, k=kp): return k * Fr(1, V) * N[0] * N[1]
def am(N, k=km): return k * N[2]
for N, M in zip(S, S[1:]):
    assert w(N) * ap(N) == w(M) * am(M)
    tot = sum(N) + sum(M)
    F = 1 / (1 + Fr(tot, 3*V))                # crowding factor on the edge
    assert F != 1 and w(N) * ap(N) * F == w(M) * am(M) * F
    assert w(N) * ap(N, 2*kp) != w(M) * am(M)   # control: k+/k- != K

# same zero and sign, different laws
x, y = sp.symbols('x y', positive=True)     # x = k+ c^alpha, y = k- c^beta
for p in (sp.Rational(1, 2), 2, 3):
    assert (x**p - y**p).subs(y, x) == 0
    for vx, vy in ((2, 5), (5, 2)):
        assert sp.sign(vx**p - vy**p) == sp.sign(vx - vy)
assert sp.simplify((x**2 - y**2)/(x - y) - 1) != 0

# enzyme: elementary steps, overall not mass action
k1, m1, k2, m2, E0, s, P, ES = sp.symbols('k1 m1 k2 m2 E0 s P ES', positive=True)
es = sp.solve((k1*(E0-ES)*s + m2*(E0-ES)*P - (m1+k2)*ES), ES)[0]
r = sp.factor(k1*(E0-es)*s - m1*es)
target = E0*(k1*k2*s - m1*m2*P)/(m1+k2+k1*s+m2*P)
assert sp.simplify(r - target) == 0
assert sp.simplify(target.subs(P, s*k1*k2/(m1*m2))) == 0
assert sp.simplify(sp.diff(target, s, 2)) != 0

# compartments and fluctuations
cA, cB = (2, 0), (0, 2)
assert Fr(sum(a*b for a, b in zip(cA, cB)), 2) == 0 and Fr(sum(cA), 2)*Fr(sum(cB), 2) == 1
assert Fr(1*0 + 3*2, 2) == 3 != 2*1
assert 2*(2-1) != 2**2                      # sharp numbers: N(N-1) is not N^2
print("F02 ok")
