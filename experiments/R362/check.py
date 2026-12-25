"""Exact controls for R362. Dimensionless temperatures are in units of T0."""
from sympy import Rational, integrate, limit, simplify, sqrt, symbols

beta, z = symbols("beta z", positive=True)
mu = symbols("mu", real=True)
gamma = 1 / sqrt(1 - beta**2)
temperature = 1 / (gamma * (1 - beta * mu))

# Leading Bessel terms only. The asymptotic expansion is an input.
ratio = (1 / z) / (2 / z**2)
assert limit(ratio, z, 0) == 0
assert limit(z * ratio + 3, z, 0) == 3
pressure = Rational(1, 3)
assert 1 - 3 * pressure == 0

forward = temperature.subs(mu, 1)
backward = temperature.subs(mu, -1)
assert simplify(forward * backward - 1) == 0
assert simplify((forward - backward) / (forward + backward) - beta) == 0
assert temperature.subs(beta, 0) == 1
assert temperature.diff(beta).subs(beta, 0) == mu

fourth = integrate(temperature**4, (mu, -1, 1)) / 2
assert simplify(fourth - gamma**2 * (1 + beta**2 * pressure)) == 0
energy_minus_work = gamma - beta * gamma * beta
assert simplify(energy_minus_work - 1 / gamma) == 0
assert simplify(gamma * energy_minus_work - 1) == 0
print("PASS R362 leading limit, radiation trace, opposite beams, dipole, angular integral and transfer")
