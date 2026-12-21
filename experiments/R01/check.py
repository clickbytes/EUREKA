"""A-B witnesses and C-D controls. Energies scaled by L, speeds by c."""
import sympy as s

p, v = s.symbols('p v', real=True)
b, m, U, L, c = s.symbols('b m U L c', positive=True)
H = U + m*b**2*s.log(s.cosh(p/(m*b)))
assert H.subs(p, 0) == U
assert H.diff(p, 2).subs(p, 0) == 1/m
assert s.limit(H.diff(p), p, s.oo) == b
for final in [1, 2]:
    states = [(3, 2), (2, final)]
    laws = [H.subs({U: energy, m: mass, b: 1}) for energy, mass in states]
    assert (laws[0]-laws[1]).subs(p, 0) == 1
    print('A/B: loss', 2-final)
gamma = 1/s.sqrt(1-(v/c)**2)
pulses = [L*gamma*(1+sign*v/c)/2 for sign in (-1, 1)]
assert s.simplify(sum(pulses)-L*gamma) == 0
assert s.limit((sum(pulses)-L)/v**2, v, 0) == L/(2*c**2)
for beta, expected in [(0, 1), (s.Rational(3, 5), s.Rational(5, 4))]:
    assert s.simplify(sum(pulses).subs(v, beta*c)/L-expected) == 0
pair = s.Matrix([L/(2*c), L/(2*c)]) + s.Matrix([L/(2*c), -L/(2*c)])
assert s.solve(m*c-pair[0], m) == [L/c**2] and pair[1] == 0
print('C/D: PASS')
