"""R249 F04 exact checks: anomaly conditions for one generation."""
import sympy as sp

q, u, d, l, e, n, h = sp.symbols("q u d l e n h")
R = sp.Rational
su3 = lambda s: 2 * s[q] + s[u] + s[d]
su2 = lambda s: 3 * s[q] + s[l]
cub = lambda s: 6 * s[q]**3 + 3 * s[u]**3 + 3 * s[d]**3 + 2 * s[l]**3 + s[e]**3 + s[n]**3
grav = lambda s: 6 * s[q] + 3 * s[u] + 3 * s[d] + 2 * s[l] + s[e] + s[n]
ALL = [su3, su2, cub, grav]
sym = {q: q, u: u, d: d, l: l, e: e, n: n, h: h}
yuk = [q + u + h, q + d - h, l + e - h]
SM = {q: R(1, 6), u: -R(2, 3), d: R(1, 3), l: -R(1, 2), e: 1, n: 0, h: R(1, 2)}
assert all(c(SM) == 0 for c in ALL) and all(y.subs(SM) == 0 for y in yuk)

# No Higgs, no nu^c, all four conditions: exactly two branches up to u<->d.
linear = {d: -2 * q - u, l: -3 * q, e: 6 * q, n: 0}
s = {**sym, **{k: v for k, v in linear.items()}}
assert su3(s) == 0 and su2(s) == 0 and sp.expand(grav(s)) == 0
assert sp.factor(cub(s)) == sp.factor(18 * q * (2 * q - u) * (4 * q + u))
# Three conditions without gravity: e^3 = 72 q^3 + 36 q^2 u + 18 q u^2.
s3 = {**sym, d: -2 * q - u, l: -3 * q, n: 0}
assert sp.expand(cub(s3) - (e**3 - 72 * q**3 - 36 * q**2 * u - 18 * q * u**2)) == 0

def check(point, dropped):
    for c in ALL:
        value = sp.simplify(c(point))
        assert (value != 0) if c is dropped else (value == 0), (dropped, value)

base = {n: 0, h: 0}
# Drop gravity.
cm = {**base, q: 1, u: 0, d: -2, l: -3, e: sp.cbrt(72)}
check(cm, grav); assert cm[e].is_rational is False
# Drop SU(3)^2.
r1, r2 = sp.solve(sp.Symbol("t")**2 - sp.Symbol("t") - 8)
cm = {**base, q: 1, u: r1, d: r2, l: -3, e: -3}
check(cm, su3); assert r1.is_rational is False
# Drop SU(2)^2.
t = sp.Symbol("t")
r1, r2 = sp.solve(t**2 + 2 * t - R(5, 3))
cm = {**base, q: 1, u: r1, d: r2, l: -2, e: 4}
check(cm, su2); assert r1.is_rational is False
# Drop the cubic condition.
cm = {**base, q: 1, u: sp.sqrt(2), d: -2 - sp.sqrt(2), l: -3, e: 6}
check(cm, cub)

# With the three Yukawa couplings (no nu^c).
Ys = {u: -q - h, d: h - q, e: h - l, n: 0}
s = {**sym, **Ys}
assert su3(s) == 0
s = {**s, l: -3 * q, e: h + 3 * q}
assert su2(s) == 0 and sp.expand(cub(s) - (h - 3 * q)**3) == 0
assert sp.expand(grav(s) - (h - 3 * q)) == 0          # vanishes once the cubic gives h = 3q
# Gravity and cubic, without SU(2)^2: l = -h then h = 3 q.
s = {**sym, **Ys}
assert sp.expand(grav(s) - (l + h)) == 0
s = {**s, l: -h, e: 2 * h}
assert sp.factor(cub(s)) == sp.factor(6 * h**2 * (h - 3 * q))
# SU(2)^2 and gravity, without the cubic condition: h = 3 q.
assert sp.expand((l + h).subs(l, -3 * q)) == h - 3 * q
# Only one of the three: a free irrational direction (classical theory with Yukawas).
def yukpoint(Q, L, H):
    return {q: Q, l: L, h: H, u: -Q - H, d: H - Q, e: H - L, n: 0}
p = yukpoint(1, -sp.sqrt(2), sp.sqrt(2))       # gravity only
check_vals = [c(p) for c in ALL]
assert sp.expand(check_vals[3]) == 0 and sp.expand(check_vals[0]) == 0
assert sp.expand(check_vals[1]) != 0
p = yukpoint(sp.sqrt(2), -3 * sp.sqrt(2), 1)   # SU(2)^2 only
assert sp.expand(su2(p)) == 0 and sp.expand(cub(p)) != 0 and sp.expand(grav(p)) != 0

p = yukpoint((7 - sp.sqrt(2)) / 18, sp.sqrt(2), 1)   # cubic only
assert sp.expand(cub(p)) == 0 and sp.expand(su2(p)) != 0 and sp.expand(grav(p)) != 0

# Without Yukawas the Higgs charge is free: Q = T3 + Y/(2h) irrational.
h2 = sp.sqrt(2) / 2
assert all(c(SM) == 0 for c in ALL)
assert (R(1, 2) + SM[q] / (2 * h2)).is_rational is False

# Right-handed neutrino with Dirac Yukawas: one free parameter (B - L).
s = {q: q, l: -3 * q, h: h, u: -q - h, d: h - q, e: h + 3 * q, n: 3 * q - h}
assert n is not None and sp.expand(l + n + h).subs({l: s[l], n: s[n]}) == 0
assert all(sp.expand(c(s)) == 0 for c in ALL)
# Majorana mass 2 n = 0 gives h = 3 q.
assert sp.solve(2 * s[n], h) == [3 * q]
# Charges with h = 1/2 normalisation: Q = SM + eps (B-L).
eps = sp.symbols("eps")
p = {k: sp.sympify(v).subs({q: R(1, 6) + eps / 3, h: R(1, 2)}) for k, v in s.items()}
Qu, Qd = R(1, 2) + p[q], -R(1, 2) + p[q]
Qe, Qnu = -R(1, 2) + p[l], R(1, 2) + p[l]
proton, neutron = 2 * Qu + Qd, Qu + 2 * Qd
assert sp.expand(proton - (1 + eps)) == 0 and sp.expand(neutron - eps) == 0
assert sp.expand(Qe + 1 + eps) == 0 and sp.expand(Qnu + eps) == 0
assert sp.expand(proton + Qe) == 0 and sp.expand(-Qu + p[u] * 1) == sp.expand(-Qu + p[u])
assert sp.expand(p[u] + Qu) == 0 and sp.expand(p[d] + Qd) == 0 and sp.expand(p[e] + Qe) == 0

# Vector-like pair of irrational hypercharge: invisible to all conditions.
y = sp.sqrt(2)
assert y + (-y) == 0 and y**3 + (-y)**3 == 0
# Three generations: every anomaly of L_e - L_mu, mixed ones included.
eps = sp.symbols("eps")
tot = lambda k: sum(2 * (-R(1, 2) + eps * s_)**k + (1 - eps * s_)**k for s_ in (1, -1))
base = lambda k: 2 * (2 * (-R(1, 2))**k + 1)
assert sp.expand(tot(1) - base(1)) == 0            # gravity, linear in the shift
assert sp.expand(tot(3) - base(3)) == 0            # Y^3, Y^2 X, Y X^2, X^3
assert sum(2 * eps * s_ for s_ in (1, -1)) == 0    # SU(2)^2

# Every subset of the mass terms U, D, E on the three anomaly branches.
a = sp.symbols("a")
branches = {"A": (q, -4*q, 2*q, -3*q, 6*q), "B": (q, 2*q, -4*q, -3*q, 6*q), "C": (0, a, -a, 0, 0)}
def solve_h(name, terms):
    Q, U, D, L, E = [sp.sympify(v) for v in branches[name]]
    eq = {"U": Q + U + h, "D": Q + D - h, "E": L + E - h}
    sols = sp.solve([eq[t] for t in terms], [h], dict=True)
    return [s_[h] for s_ in sols if s_[h] != 0]          # h = 0 is excluded
table = {"E": (3*q, 3*q, None), "U": (3*q, -3*q, -a), "D": (3*q, -3*q, -a),
         "UD": (3*q, -3*q, -a), "UE": (3*q, None, None), "DE": (3*q, None, None),
         "UDE": (3*q, None, None)}
for terms, row in table.items():
    for name, want in zip("ABC", row):
        got = solve_h(name, terms)
        assert got == ([] if want is None else [want]), (terms, name, got)
def qset(Q, U, D, L, E, H):
    f = lambda y: sp.Rational(y) / (2 * H)
    return [R(1, 2) + f(Q), -R(1, 2) + f(Q), f(U), f(D), R(1, 2) + f(L), -R(1, 2) + f(L), f(E)]
obs = qset(1, -4, 2, -3, 6, 3)
b = qset(1, 2, -4, -3, 6, -3)
assert sorted(b) == sorted(-c for c in obs)               # photon sign reversed
assert sorted(qset(0, 1, -1, 0, 0, -1)) == sorted([R(1, 2), -R(1, 2), -R(1, 2), R(1, 2), R(1, 2), -R(1, 2), 0])
print("F04 ok")
