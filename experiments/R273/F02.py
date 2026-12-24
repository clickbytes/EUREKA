#!/usr/bin/env python
"""R273/F02: locality. Noether balance for a nonlocal action; FR24 dimension count."""
import sympy as sp

# discrete stand-in for a two-body action nonlocal in time
N = 5
x1 = sp.symbols(f'a0:{N}'); x2 = sp.symbols(f'b0:{N}')
w = {(i, j): sp.Rational(1, 1 + abs(i - j) + (i + 2 * j) % 3) for i in range(N) for j in range(N)}
S = sum(w[i, j] * ((x1[i] - x2[j])**4 - (x1[i] - x2[j])**2) for i in range(N) for j in range(N))
total = sum(sp.diff(S, v) for v in x1 + x2)
assert sp.expand(total) == 0                      # translation invariance: total impulse zero
bad = S + sum(v**2 for v in x1)                   # negative control: a fixed centre
assert sp.expand(sum(sp.diff(bad, v) for v in x1 + x2)) != 0

# continuum time shift: integral of F.v for a shift-invariant kernel on a periodic domain
t, s = sp.symbols('t s')
p, q = sp.cos(t), sp.sin(2 * t) + sp.cos(t) / 3
K = lambda u: 2 + sp.cos(u) + sp.sin(u) / 2       # kernel of t - s only, not even
two = lambda f: sp.integrate(sp.expand(sp.expand_trig(f).rewrite(sp.exp)), (t, 0, 2 * sp.pi), (s, 0, 2 * sp.pi))
def shifted_action(da, db):
    return K(t - s) * (p.subs(t, t + da)) * (q.subs(t, s + db))
e = sp.symbols('e')
d = sp.diff(shifted_action(e, e), e).subs(e, 0)
val = two(d)
assert sp.simplify(val) == 0

# FR24: scale-free polynomial vector interactions in n space-time dimensions
def terms(n):
    out = []
    for m in range(3, 13):
        kd = sp.Integer(n) - sp.Rational(m * (n - 2), 2)
        if kd >= 0 and kd.is_integer and (m + kd) % 2 == 0:   # even index count for a scalar
            out.append((m, int(kd)))
    return out
assert terms(4) == [(3, 1), (4, 0)]
for n in range(5, 13):
    assert terms(n) == []                          # D_space >= 4: only the free theory
assert terms(3) != []                              # control: D_space = 2 has interactions
print('PASS R273/F02')
