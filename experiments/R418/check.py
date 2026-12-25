"""Exact controls for recurring phase states and finite-record ambiguity."""
import sympy as sp

sigma, initial, rate, amplitude, weight = sp.symbols(
    "sigma initial rate amplitude weight", positive=True)
phase = initial+rate*sigma
Q = amplitude*sp.sin(phase)
velocity = sp.diff(Q, sigma)
assert sp.simplify(sp.diff(velocity, sigma)+rate**2*Q) == 0
energy = sp.simplify((velocity**2+rate**2*Q**2)/2)
assert energy == rate**2*amplitude**2/2
period = 2*sp.pi/rate
assert sp.trigsimp(Q.subs(sigma, sigma+period)-Q) == 0
assert sp.trigsimp(velocity.subs(sigma, sigma+period)-velocity) == 0
assert energy.subs(amplitude, 0) == 0
ell, dQ = sp.symbols("ell dQ", positive=True)
action = -weight*ell+dQ**2/(2*ell)-ell*rate**2*Q**2/2
variation = sp.diff(action, ell).subs(dQ, ell*velocity)
assert sp.trigsimp(variation+weight+energy) == 0
assert sp.sin(sp.pi/6) == sp.sin(5*sp.pi/6)
assert sp.cos(sp.pi/6) == -sp.cos(5*sp.pi/6)
for turns in (1, 2, 71):
    assert sp.exp(2*sp.pi*sp.I*turns) == 1
    assert sp.floor(turns+sp.Rational(1, 4))-sp.floor(sp.Rational(1, 4)) == turns
assert sp.Rational(3, 2)*2 == 3
assert (sp.Rational(3, 2)*1).is_integer is False
assert 99**2-2*70**2 == 1
assert sp.simplify((99-70*sp.sqrt(2))*(99+70*sp.sqrt(2))) == 1
assert sp.Rational(7, 5)**2 < 2
assert 99 + 70*sp.Rational(7, 5) == 197
assert sp.Rational(1, 197) < 2*sp.Rational(1, 384)
assert sp.floor(1-sp.Rational(1, 1000)) == 0
assert sp.floor(1+sp.Rational(1, 1000)) == 1
assert sp.floor(-sp.Rational(1, 4)+1)-sp.floor(-sp.Rational(1, 4)) == 1
assert 1 % 7 == 71 % 7 and 1 != 71
print("R418 phase law, lapse derivative, repeated states, opposite crossings and rational recurrence PASS")
