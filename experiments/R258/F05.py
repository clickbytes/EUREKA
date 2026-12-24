"""Exact checks for F05."""
import sympy as sp
from common import x, zero, defects, parts

I = sp.I
k, tau = sp.symbols("k tau", positive=True)
# relaxing flux obeys the relations
assert all(zero(d) for d in defects(2 / (1 - 3 * I * x)))
# classical fluctuation relation: x chi'' >= 0 for a damped oscillator
im = parts(1 / (4 - x**2 - I * x))[1]
assert zero(x * im - x**2 / ((4 - x**2) ** 2 + x**2))
# static value from the spectrum: (2/pi) int_0^oo chi''/x = chi(0)
t = sp.symbols("t", positive=True)
assert zero(sp.integrate(1 / (1 + t**2), (t, 0, sp.oo)) * 2 / sp.pi - 1)
print("F05 ok")
