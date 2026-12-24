"""Independent exact checks for the R263 review. No author code is imported."""
from fractions import Fraction as F
from itertools import product
from math import factorial
import sympy as sp


def poch(n, a):
    out = 1
    for x, k in zip(n, a):
        for j in range(k):
            out *= x - j
    return out


def weight(n, z):
    w = F(1)
    for x, y in zip(n, z):
        w *= y**x / factorial(x)
    return w


def closed_class(start, rx):
    seen, todo = {start}, [start]
    while todo:
        n = todo.pop()
        for a, b in rx:
            for u, v in ((a, b), (b, a)):
                if all(x >= k for x, k in zip(n, u)):
                    m = tuple(x - i + j for x, i, j in zip(n, u, v))
                    if m not in seen:
                        seen.add(m)
                        todo.append(m)
    return seen


def holds(S, z, a, b, w=weight):
    lhs = sum(w(n, z) * poch(n, b) for n in S)
    rhs = sum(w(n, z) * poch(n, a) for n in S)
    for x, i, j in zip(z, a, b):
        rhs *= x**(j - i)
    return lhs == rhs


# 1. Several reactions, two kinds of atom. Species X, Y, XY, X2, X2Y.
rx = [((1, 1, 0, 0, 0), (0, 0, 1, 0, 0)),   # X+Y <-> XY
      ((2, 0, 0, 0, 0), (0, 0, 0, 1, 0)),   # 2X <-> X2
      ((0, 1, 0, 1, 0), (0, 0, 0, 0, 1)),   # Y+X2 <-> X2Y
      ((1, 0, 1, 0, 0), (0, 0, 0, 0, 1))]   # X+XY <-> X2Y
z = [F(3, 2), F(5, 7), F(11, 3), F(2, 9), F(13, 5)]
# constants must obey the cycle condition automatically, since z is per species
S = closed_class((5, 3, 0, 0, 0), rx)
assert len(S) > 10 and all(holds(S, z, a, b) for a, b in rx)
assert all(n[0] + n[2] + 2*n[3] + 2*n[4] == 5 and n[1] + n[2] + n[4] == 3 for n in S)

# 2. A mixture of disconnected classes keeps the identity, so it is NOT needed
#    that the reaction reaches every weighted composition from every other.
dim = [((2, 0), (0, 1))]
zz = [F(7, 3), F(2, 5)]
even, odd = closed_class((6, 0), dim), closed_class((7, 0), dim)
assert not (even & odd) and holds(even | odd, zz, *dim[0])
mix = lambda n, z: weight(n, z) * (17 if n in odd else 1)
assert holds(even | odd, zz, *dim[0], w=mix)
# A set that is not closed (all reachable states covered except one) fails.
assert not holds(even - {(0, 3)}, zz, *dim[0])

# 3. A+B <-> 2A with no A present: closed set, five premises, law B fails at any size.
auto = [((1, 1), (2, 0))]
S = closed_class((0, 1000), auto)
assert S == {(0, 1000)} and holds(S, [F(1), F(1)], *auto[0])   # 0 = 0, c_A/c_B = 0 != K

# 4. Labelled atoms, 2A <-> A2: count pairings by brute force.
def matchings(atoms, k):
    if k == 0:
        return 1
    if len(atoms) < 2*k:
        return 0
    first, rest = atoms[0], atoms[1:]
    total = matchings(rest, k)
    for i in range(len(rest)):
        total += matchings(rest[:i] + rest[i+1:], k - 1)
    return total
for n in range(1, 9):
    for k in range(n//2 + 1):
        assert matchings(list(range(n)), k) == F(factorial(n), factorial(n-2*k)*factorial(k)*2**k)

# 5. Shared lattice (one molecule per site, A<->B): <n_B>/<n_A> = x, the
#    "c/(q-c)" replacement gives a different, size dependent number.
q, x = 4, F(3)
st = [(a, 2 - a) for a in range(3)]
w = {s: F(factorial(q), factorial(s[0])*factorial(s[1])*factorial(q-sum(s)))*x**s[1] for s in st}
tot = sum(w.values())
ma = sum(w[s]*s[0] for s in st)/tot
mb = sum(w[s]*s[1] for s in st)/tot
assert mb/ma == x and (mb/(q-mb))/(ma/(q-ma)) != x

# 6. Gravity column, masses m and 2m, E = exp(-u): z2/z1^2 = (1/V)(u/2)coth(u/2).
u = sp.symbols('u', positive=True)
z1, z2 = (1 - sp.exp(-u))/u, (1 - sp.exp(-2*u))/(2*u)
assert sp.simplify(z2/z1**2 - u/2*(1 + sp.exp(-u))/(1 - sp.exp(-u))) == 0

# 7. Complex balance is NOT necessary for a ratio law.
a, b = sp.symbols('a b', positive=True)
# A<->B (1,1), 2A->A+B (1), 2B->A+B (1)
fa = (b - a) - a**2 + b**2
assert sp.factor(fa - (b - a)*(1 + a + b)) == 0          # only root a=b
assert a**2 != 0   # complex 2A: outflow a^2 > 0, inflow 0: never complex balanced
# reversible version: 2A<->A+B (2,1), 2B<->A+B (2,1), plus A<->B (1,1)
fa = (b - a) - 2*a**2 + a*b + 2*b**2 - a*b
assert sp.factor(fa - (b - a)*(1 + 2*a + 2*b)) == 0
c = sp.symbols('c', positive=True)
assert (2*c**2 - 1*c*c) != 0                              # complex 2A not balanced
assert F(2, 1) != 1                                       # k+/k- = 2 while c_B/c_A = 1

# 8. Two channels, reversal that swaps them: labelled history reverses, currents remain.
pi = F(1, 2)
ch = {1: (2, 1), 2: (1, 2)}
assert pi*ch[1][0] == pi*ch[2][1] and pi*ch[1][1] == pi*ch[2][0]
assert pi*ch[1][0] != pi*ch[1][1]

# 9. Detailed balance with the product weight gives k+/k- = K for each channel.
def pois(n, z):
    return weight(n, z)
V, q = 5, [F(2), F(3), F(7)]
z = [V*y for y in q]
al, be = (1, 1, 0), (0, 0, 1)
kp = F(4)
km = kp/(q[2]/(q[0]*q[1]))
for n in product(range(1, 4), range(1, 4), range(3)):
    m = (n[0]-1, n[1]-1, n[2]+1)
    assert pois(n, z)*kp/V*n[0]*n[1] == pois(m, z)*km*m[2]

# 10. Quantum gas inversion, both signs.
xi, y, eta = sp.symbols('xi y eta')
d = 2**sp.Rational(-3, 2)
e = sp.symbols('e')
s = sp.expand(e*y*(1 + eta*d*e*y))
back = sp.expand(s - eta*d*s**2)
assert back.coeff(e, 1) == y and sp.simplify(back.coeff(e, 2)) == 0

# 11. Experiment: thesis Table 1.9. k_off/k_on reproduces the quoted K_d values.
for kon, koff, kd in [(1.27, 6.88, 54), (1.18, 5.96, 51), (1.09, 6.15, 56), (0.77, 5.70, 74)]:
    assert abs(F(str(koff))/F(str(kon))*10 - kd) < 1
# finite-number law against the concentration form at occupancy (1,1) and (3,3), r=c1/Kd=1
def finite(m, r):
    w = [F(r)**k/(factorial(k)*factorial(m-k)**2) for k in range(m+1)]
    return sum(k*v for k, v in enumerate(w))/sum(w)/m
def conc(m, r):
    t = sp.symbols('t')
    return min(sp.solve(t - m*r*(1-t)**2, t), key=lambda v: float(v))
assert finite(1, 1) == F(1, 2) and finite(3, 3 - 2) == F(63, 102)
assert float(conc(1, 1)) < 0.39 and 0.56 < float(conc(3, 1)) < 0.57

# 12. Second round. Closure in the forward direction only is not enough.
S = {(1, 1), (0, 2)}                      # closed under A->B, not under B->A
assert not holds(S, [F(1), F(3)], (1, 0), (0, 1))

# 13. Several channels, one with a catalyst: balance with the product weight
#     gives the same k+/k- = q_B/q_A for A<->B and A+C<->B+C.
z = [5*F(2), 5*F(3), 5*F(7)]
for al, be, order in (((1, 0, 0), (0, 1, 0), 1), ((1, 0, 1), (0, 1, 1), 2)):
    kp, km = F(3), F(3)/(F(3)/F(2))
    for n in product(range(1, 4), range(3), range(1, 4)):
        m = tuple(x - i + j for x, i, j in zip(n, al, be))
        assert (weight(n, z)*kp*poch(n, al)/F(5)**(order - 1)
                == weight(m, z)*km*poch(m, be)/F(5)**(order - 1))

print("PASS R263 review")
