"""R221/F05: K from three velocities, errors, resynchronization."""
import sympy as sp

u, v, w, K, h, s, V = sp.symbols("u v w K h s V")
F = (u + v - w) / (u * v * w)
comp = (u + v) / (1 + K * u * v)
assert sp.cancel(F.subs(w, comp) - K) == 0
assert sp.cancel(F.subs(w, u + v)) == 0
assert sp.cancel(sp.diff(F, u) - (w - v) / (u**2 * v * w)) == 0
assert sp.cancel(sp.diff(F, v) - (w - u) / (u * v**2 * w)) == 0
assert sp.cancel(sp.diff(F, w) + (u + v) / (u * v * w**2)) == 0
var = sum(sp.diff(F, z) ** 2 for z in (u, v, w)).subs({u: s, v: s, w: 2 * s})
assert sp.cancel(var - 3 / (4 * s**6)) == 0
e = sp.symbols("e")
assert sp.cancel(F.subs({u: (1 + e) * u, v: (1 + e) * v, w: (1 + e) * w}, simultaneous=True) - F / (1 + e) ** 2) == 0
re = lambda z: z / (1 - h * z)
wt = re(comp)
Kt = F.subs({u: re(u), v: re(v), w: wt}, simultaneous=True)
assert sp.cancel(Kt - (K - 2 * h / wt - h**2)) == 0
assert sp.cancel(Kt - K) != 0  # negative control
assert sp.solve(sp.numer(sp.together((V + v) / (1 + K * v * V) - V)), V) in ([-1 / sp.sqrt(K), 1 / sp.sqrt(K)], [-sp.sqrt(1 / K), sp.sqrt(1 / K)])
print("ok F05")
