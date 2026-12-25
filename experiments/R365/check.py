"""Exact controls on the positive three-line domain."""
import sympy as sp

a, b, d, scale = sp.symbols("a b d scale", positive=True)
beta = sp.symbols("beta", real=True)
gamma = 1 / sp.sqrt(1 - beta**2)
assert sp.simplify((gamma*(1 - beta))**2 - (1 - beta)/(1 + beta)) == 0


def ratios(lines):
    first, second, third = lines
    return second/first, third/first


lines = sp.Matrix([a, b, d])
assert ratios(scale*lines) == ratios(lines)
assert a*sp.Matrix([1, *ratios(lines)]) == lines
example = sp.Matrix([1, 2, 3])
alternative = sp.Matrix([1, 2, 4])
assert ratios(1000*example) == ratios(example)
assert ratios(sp.ones(3, 1)) == (1, 1)
assert ratios(example)[0] == ratios(alternative)[0]
assert ratios(example)[1] != ratios(alternative)[1]
assert sp.diag(1, 1, sp.Rational(4, 3))*example == alternative
print("R365 common scale, Doppler, reconstruction, ties and discarded channel PASS")
