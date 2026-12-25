"""Exact controls for conformal rays, ticks and phase sensitivity."""
import sympy as sp

t, x = sp.symbols("t x", real=True)
c, T, L, nu, scale, gain, source, receiver = sp.symbols(
    "c T L nu scale gain source receiver", positive=True)
omega = 1+t**2/T**2
metric = sp.diag(-c**2, 1)
changed = omega**2*metric
phase = -nu*(t-x/c)
coords = (t, x)
wave = sp.Matrix([sp.diff(phase, coord) for coord in coords])
generator = metric.inv()*wave
rescaled = changed.inv()*wave
assert (wave.T*generator)[0] == 0
assert sp.simplify(rescaled-generator/omega**2) == sp.zeros(2, 1)
observer = sp.Matrix([1, 0])
assert sp.simplify(-(wave.T*observer)[0]/omega-nu/omega) == 0
assert sp.simplify(phase.subs({x: L, t: t+L/c})-phase.subs(x, 0)) == 0
assert sp.simplify((nu/source)/(nu/receiver)*(source/receiver)) == 1
assert (omega.subs(t, 0)/omega.subs(t, T)) == sp.Rational(1, 2)
assert sp.integrate(nu*omega, (t, 0, T)) == 4*nu*T/3
assert sp.integrate(nu*omega, (t, T, 2*T)) == 10*nu*T/3
assert sp.integrate((nu/omega)*omega*gain, (t, 0, T)) == gain*nu*T
# Connection difference applied to the original null tangent (1,c).
tangent = sp.Matrix([1, c])
shift = sp.Matrix([0, 0])
for i in range(2):
    for j in range(2):
        for k in range(2):
            for m in range(2):
                combination = (sp.diff(changed[m, k], coords[j])
                               + sp.diff(changed[m, j], coords[k])
                               - sp.diff(changed[j, k], coords[m]))
                shift[i] += changed.inv()[i, m]*combination*tangent[j]*tangent[k]/2
assert sp.simplify(shift-2*sp.diff(omega, t)*tangent/omega) == sp.zeros(2, 1)
assert sp.simplify(sp.diff(omega**-2, t)*tangent + shift/omega**2) == sp.zeros(2, 1)
ka, kb, sigma, chi, delta = sp.symbols("ka kb sigma chi delta", real=True)
response = sp.Matrix([[1, ka], [1, kb]])
assert response.det() == kb-ka
value_a, value_b = response*sp.Matrix([sigma, chi])
assert sp.simplify((value_a-value_b)/(ka-kb)-chi) == 0
assert sp.simplify((ka*value_b-kb*value_a)/(ka-kb)-sigma) == 0
assert sp.expand(sigma-ka*delta+ka*(chi+delta)-value_a) == 0
assert response.subs(kb, ka).rank() == 1
assert sp.Matrix([[0, ka], [0, kb]])*sp.Matrix([1, 0]) == sp.zeros(2, 1)
assert 6*sp.Rational(2, 3) == 4 and 6/sp.Rational(2, 3) == 9
print("R385 null transport, matched phase, varying scale, fixed calibrations and rank PASS")
