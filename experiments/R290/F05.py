"""R290/F05: sizes of the model estimates (rational and high-precision arithmetic)."""
import sympy as sp

hbar = sp.Rational(6582119569, 10**25)  # eV s
half = sp.Rational(25785, 10**4) * 3600
G = hbar * sp.log(2) / half
assert sp.Rational(48, 10**21) < sp.N(G, 30) < sp.Rational(50, 10**21)
assert sp.N(G / sp.pi, 30) < sp.Rational(2, 10**20)
amp = sp.sqrt(sp.Rational(1, 2**45))
assert sp.Rational(16, 10**8) < sp.N(amp, 30) < sp.Rational(18, 10**8)
Gd = hbar / sp.Rational(44778, 10**14)  # tau = 0.44778 ns
ratio = Gd / 2
assert sp.Rational(7, 10**7) < ratio < sp.Rational(8, 10**7)
# crossover x = Gamma t: exp(-x/2) = (Gamma/w0)^2 / (2 pi x)
f = lambda x: sp.N(-sp.Rational(x, 2) - sp.log(ratio**2 / (2 * sp.pi * x)), 30)
assert f(55) > 0 > f(75)
assert f(10) > 0  # negative control: at 10 lifetimes the edge term is still far smaller
print("PASS F05")
