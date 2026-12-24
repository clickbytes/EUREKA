"""R251 F01: violations of the heat statement by consistent systems."""
from sympy import (Rational, cosh, diff, exp, limit, ln, log, oo, pi, simplify,
                   sinh, symbols, tanh, coth)

T, V, V1, V2, N, k, x, B, mu, c = symbols("T V V1 V2 N k x B mu c", positive=True)

# M1 ideal gas: S = d_T(kT ln Z), Stirling constants absorbed in c
F = -k * T * (N * log(V) + Rational(3, 2) * N * log(c * T))
S = -diff(F, T)
d = S.subs(V, V2) - S.subs(V, V1)
assert diff(d, T) == 0 and simplify(d - N * k * (log(V2) - log(V1))) == 0
assert limit(S.subs({N: 1, k: 1, V: 1, c: 1}), T, 0, "+") == -oo
assert simplify(T * diff(S, T) - Rational(3, 2) * N * k) == 0

# M2 two-state spins
Fs = -N * k * T * log(2 * cosh(mu * B / (k * T)))
Ss = -diff(Fs, T)
X = mu * B / (k * T)
assert simplify(Ss - N * k * (log(2 * cosh(X)) - X * tanh(X))) == 0
assert simplify(diff(Ss, B) - diff(-diff(Fs, B), T)) == 0          # Maxwell
assert simplify(T * diff(Ss, T) - N * k * X**2 / cosh(X) ** 2) == 0  # C >= 0
s = log(2 * cosh(x)) - x * tanh(x)
lim = limit((x + log(1 + exp(-2 * x))) - x * tanh(x).rewrite(exp), x, oo)
assert lim == 0 and s.subs(x, 0) == log(2)

# M3 classical axes: Z = 4 pi sinh(x)/x
sc = log(4 * pi * sinh(x) / x) - x * coth(x) + 1
Fc = -k * T * log(4 * pi * sinh(mu * B / (k * T)) / (mu * B / (k * T)))
assert simplify(-diff(Fc, T) / k - sc.subs(x, X)) == 0
# large x: sinh x = e^x(1-e^{-2x})/2, so sc - ln(4 pi) - (1 - ln 2x) -> 0
rest = log(1 - exp(-2 * x)) + x * (1 - coth(x).rewrite(exp))
assert limit(rest, x, oo) == 0

# negative control: a gapped two-level system with unique ground state obeys HS
sg = log(1 + exp(-x)) + x / (exp(x) + 1)
assert limit(sg, x, oo) == 0 and sg.subs(x, 0) == log(2)
# M4: one against two ground states, C > 0 on both sides
for g in (1, 2):
    sg_ = log(g + exp(-x)) + x * exp(-x) / (g + exp(-x))
    assert limit(sg_, x, oo) == log(g)
    b = 1 / T
    zT = log(g + exp(-b)) + b * exp(-b) / (g + exp(-b))
    assert simplify(T * diff(zT, T) - g * b**2 * exp(-b) / (g + exp(-b)) ** 2) == 0

# classical oscillators: one ground point for every frequency, HS fails
w = symbols("w", positive=True)
So = -diff(-T * log(T / w), T)
assert simplify(So - (log(T / w) + 1)) == 0
assert simplify(diff(So.subs(w, 1) - So.subs(w, 2), T)) == 0
assert simplify(So.subs(w, 1) - So.subs(w, 2) - log(2)) == 0
print("ok F01")
