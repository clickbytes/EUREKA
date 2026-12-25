"""Exact shell and cold-beam witness, including zero speed."""
import sympy as sp

r = sp.symbols("r", positive=True)
beta = sp.sqrt(1 - r**2)
gamma = 1 / sp.sqrt(1 - beta**2)
momentum = sp.sqrt(r**-2 - 1)
shell_energy = sp.sqrt(1 + momentum**2)
assert sp.simplify(1/gamma - 1/shell_energy) == 0
assert sp.simplify(r*gamma - 1) == 0
pressure = momentum**2/(3*shell_energy)
assert sp.simplify(shell_energy - 3*pressure - r) == 0
example = sp.Rational(4, 5)
assert beta.subs(r, example) == sp.Rational(3, 5)
assert pressure.subs(r, example) == sp.Rational(3, 20)
assert 2*shell_energy.subs(r, example) == sp.Rational(5, 2)
assert pressure.subs(r, 1) == beta.subs(r, 1) == 0
print("R356 equal readings, density, pressure, pair energy and cold limit OK")
