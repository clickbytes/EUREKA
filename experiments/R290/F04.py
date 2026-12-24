"""R290/F04 exact checks: kernels, discrete steps, repeated observation."""
import itertools
import sympy as sp

# quantum cyclic shift of L qubits, start |1>|+...+>
L = 4
states = [(1,) + rest for rest in itertools.product((0, 1), repeat=L - 1)]


def prob_one(n):
    k = n % L
    shifted = [s[k:] + s[:k] for s in states]
    return sp.Rational(sum(s[0] == 1 for s in shifted), len(states))


assert prob_one(0) == 1
assert all(prob_one(n) == sp.Rational(1, 2) for n in range(1, L))
assert prob_one(L) == 1  # negative control: the kernel fails at n = L
P = sp.ones(2) / 2
assert P * P == P
# absorbing kernel is a semigroup
t, s, G = sp.symbols("t s G", positive=True)
T = lambda u: sp.Matrix([[sp.exp(-G * u), 1 - sp.exp(-G * u)], [0, 1]])
assert (T(t) * T(s) - T(t + s)).applyfunc(sp.expand) == sp.zeros(2)
assert T(t).diff(t).subs(t, 0)[0, 1] == G  # a linear start, so infinite mean energy
# repeated observation
rate = lambda p: sp.limit(-sp.log(p) / t, t, 0, "+")
assert rate(sp.exp(-G * t)) == G
assert rate(sp.cos(G * t)**2) == 0
assert rate(1 - G * t / 2) == G / 2
k, g = sp.symbols("k g", positive=True)
r = sp.sqrt(k**2 - 4 * g**2)
a = ((k + r) / (2 * r)) * sp.exp(-(k - r) * t / 2) - ((k - r) / (2 * r)) * sp.exp(-(k + r) * t / 2)
assert sp.simplify(sp.series(a, t, 0, 3).removeO() - (1 - g**2 * t**2 / 2)) == 0
print("PASS F04")
