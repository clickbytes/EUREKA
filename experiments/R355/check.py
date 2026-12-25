"""Exact c=m=1 algebra and a two-stream crossing control."""
import sympy as sp

b, q, t = sp.symbols("b q t", real=True)
G = 1 / sp.sqrt(1 - b**2)
g = 1 / sp.sqrt(1 - q**2 - t**2)
energy = G * g * (1 + b*q)
px = G * g * (q + b)
assert sp.simplify(energy**2 - px**2 - (g*t)**2 - 1) == 0
assert sp.simplify(energy.subs(b, 0) - g) == 0
assert sp.simplify(energy.subs({q: 0, t: 0}) - G) == 0
assert sp.simplify((1 + b*q) / energy - 1/(G*g)) == 0
assert sp.simplify(energy - (px**2 + (g*t)**2)/energy - 1/energy) == 0
speed = sp.Rational(3, 5)
boost = sp.Rational(1, 3)
flux = [abs(x + boost) for x in (speed, -speed)]
assert flux[0]/sum(flux) == sp.Rational(7, 9)
assert (1 + speed*boost)/2 == sp.Rational(3, 5)
print("R355 mass shell, limits, clock weighting, trace and flux OK")
