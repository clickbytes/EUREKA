"""Algebra behind the narrowed O2 (c = 1). Not a proof of the bounds; those are hand arguments."""
import sympy as sp

t, x = sp.symbols("t x", real=True)
E, m, v, a, R, s = sp.symbols("E m v a R sigma", positive=True)

# 1. G' = integral of T^xx for a localised conserved tensor built from a potential chi.
chi = sp.exp(-x**2) * (2 + sp.cos(t))
T00, T0x, Txx = chi.diff(x, 2), -chi.diff(t, x), chi.diff(t, 2)
assert sp.simplify(T00.diff(t) + T0x.diff(x)) == 0
assert sp.simplify(T0x.diff(t) + Txx.diff(x)) == 0
line = lambda f: sp.integrate(sp.expand(f), (x, -sp.oo, sp.oo))
assert sp.simplify(line(x * T0x).diff(t) - line(Txx)) == 0
# hence integral of (-T) = E - G'
assert sp.simplify(line(T00 - Txx) - (line(T00) - line(x * T0x).diff(t))) == 0

# 2. Two crossing pulses: T = 0, E = M, centre at rest, G = E t, rms radius t.
G = 2 * (E / 2) * t
assert E * t - (G - G.subs(t, 0)) == 0          # identity: accumulated trace 0 = M tau - dG
assert G.diff(t) == E                           # G unbounded, so trace/M never tracks tau
assert G == E * t                               # saturates |G| <= E R

# 3. Free point particle: trace integral m t / gamma = m tau, G = 0.
tau = t * sp.sqrt(1 - v**2)
assert sp.simplify((m / sp.sqrt(1 - v**2)) * (1 - v**2) * t - m * tau) == 0

# 4. R421 device, E = a/R + 4 pi sigma R^2: whole trace 3 E_wall equals E at equilibrium.
U = a / R + 4 * sp.pi * s * R**2
R0 = sp.solve(U.diff(R), R)[0]
assert sp.simplify(3 * 4 * sp.pi * s * R0**2 - U.subs(R, R0)) == 0

print("PASS R423")
