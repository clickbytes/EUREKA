"""Exact confinement controls. Use c=1 and write stress integrals in energy units."""
from sympy import simplify, sqrt, symbols

m, q, n, V, W, B = symbols("m q n V W B", positive=True)
b = symbols("b", real=True)
energy = sqrt(m**2 + q**2)
pressure = n*q**2/(3*energy)
trace = n*energy - 3*pressure
assert simplify(trace - n*m**2/energy) == 0
assert pressure.subs(q, 0) == 0
assert trace.subs(m, 0) == 0

gamma = 1/sqrt(1-b**2)


def boost(rest, stress):
    return gamma*(rest + b**2*stress), gamma*b*(rest + stress)


gas_E, gas_p = boost(n*energy*V, pressure*V)
wall_E, wall_p = boost(W, -pressure*V)
assert simplify(gas_p - b*gas_E - b*pressure*V/gamma) == 0
assert gas_p.subs(b, 0) == 0
total = n*energy*V + W
assert simplify((gas_E + wall_E)**2 - (gas_p + wall_p)**2 - total**2) == 0
assert simplify(trace*V + W + 3*pressure*V - total) == 0

heat, work = symbols("heat work")
gas_change = heat - work
assert gas_change + work == heat
assert gas_change.subs(work, 0) == heat
assert total.subs(W, W+B) - total == B
print("PASS R359 F01-F05: kinetic identity, stresses, mass, work, store")
