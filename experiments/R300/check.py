"""R300 · D2 gravitation cards: exact checks of formulas and responses. No physical claim is tested."""
import json
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
v, L, M, al, y, N1, N2, n, J, a, b, beta, U = sp.symbols("v Lambda M alpha y N1 N2 n J a b beta U", positive=True)
fp, kg, f, s = sp.symbols("fp kg f s")
fA, fB = sp.symbols("fA fB")
CARDS = {c["id"]: c for c in json.loads((ROOT / "translation/D2.json").read_text(encoding="utf-8"))["cards"]}


def response(Q):
    return [sp.simplify(x * sp.diff(sp.log(Q), x)) for x in (v, L, M)]


def same(card, of, Q):
    row = next(r for r in CARDS[card]["responses"] if r["of"] == of)
    got = response(Q)
    want = [sp.sympify(row[k]) for k in ("v", "L", "M")]
    assert all(sp.simplify(g - w) == 0 for g, w in zip(got, want)), (card, of, got)
    assert sp.simplify(sum(got) - sp.sympify(row["dim"])) == 0, (card, of, "sum rule")


# Scales. m_p is the local monomial with the right logarithmic derivatives.
G, me, mp = M**-2, y * v, v**fp * L**(1 - fp)
aB, w = 1 / (al * me), al**2 * me

# F01
same("D2-01", "F r^2 = G m1 m2", G * N1 * mp * N2 * mp)
same("D2-01", "F at fixed separation in Bohr radii", G * N1 * mp * N2 * mp / (n * aB)**2)
same("D2-01", "G", G)

# F02
z = G * N1 * mp / (n * aB)
same("D2-02", "z (same kind of clock)", z)
same("D2-02", "optical electronic clock frequency", w)
# g_Cs is represented by a local monomial (v/Lambda)^kg
cs = al**4 * me**2 / mp * (v / L)**kg
same("D2-02", "caesium hyperfine frequency (kg = d ln g_Cs / d ln(v/Λ))", cs)
# redshift with varying v/Lambda: N = 1 - U at the emitter, observer at U = 0
Kj, Kk, su, e = sp.symbols("Kj Kk s_u epsilon")
zk = lambda K: sp.series(1 / ((1 - e * U) * (1 + (su + K * beta) * e * U)) - 1, e, 0, 2).removeO().coeff(e) / U
assert sp.simplify(zk(Kk) - (1 - su - Kk * beta)) == 0
assert sp.simplify((zk(Kj) - zk(Kk)) + (Kj - Kk) * beta) == 0
# against the potential read by the fall of body B, the universal part drops out at first order
fB_, = sp.symbols("f_B,")
ratio = (1 - e * (su + Kk * beta)) / (1 - e * (su + fB_ * beta)) - 1
assert sp.simplify(sp.series(ratio, e, 0, 2).removeO().coeff(e) + (Kk - fB_) * beta) == 0
K_opt, K_cs = response(w / L)[0], response(cs / L)[0]
assert sp.simplify((K_opt - K_cs) - (-(1 - fp) - kg)) == 0

# F03: gamma from a universal share f of the potential (E2, E8)
Ug = (1 - f) * U
Om2 = 1 - 2 * f * e * U
g00 = sp.expand((1 - 2 * e * Ug) * Om2).coeff(e)
gxx = sp.expand((1 + 2 * e * Ug) * Om2).coeff(e)
assert sp.simplify(g00 + 2 * U) == 0
gamma = sp.simplify(gxx / (2 * U))
assert sp.simplify(gamma - (1 - 2 * f)) == 0
bb = n * aB
theta = 2 * (1 + gamma) * G * N1 * mp / bb
assert sp.simplify(theta - 4 * (1 - f) * G * N1 * mp / bb) == 0
same("D2-03", "deflection angle θ", theta.subs(f, 0))
lg = sp.symbols("lg", positive=True)  # ln(4 r1 r2 / b^2), fixed when lengths are fixed in rods
same("D2-03", "delay Δt in atomic clock ticks", w * 2 * G * N1 * mp * lg)
assert sp.simplify(theta * bb / (z.subs(n, a) * a * aB) - 4 * (1 - f)) == 0
same("D2-03", "θ b / (z R)", sp.Integer(4))

# F04: circular orbit at fixed angular momentum J
r, Om = sp.symbols("r Omega", positive=True)
M1, M2 = N1 * mp, N2 * mp
mu, Mt = M1 * M2 / (M1 + M2), M1 + M2
sol = sp.solve([mu * Om**2 * r - G * M1 * M2 / r**2, mu * r**2 * Om - J], [r, Om], dict=True)
assert len(sol) == 1
rr, T = sp.simplify(sol[0][r]), sp.simplify(2 * sp.pi / sol[0][Om])
assert sp.simplify(rr - J**2 / (G * mu**2 * Mt)) == 0
assert sp.simplify(T - 2 * sp.pi * J**3 / (G**2 * mu**3 * Mt**2)) == 0
assert sp.simplify(T**2 - 4 * sp.pi**2 * rr**3 / (G * Mt)) == 0
same("D2-04", "radius in Bohr radii at fixed J", rr / aB)
same("D2-04", "period in clock ticks at fixed J", w * T)
same("D2-04", "(ticks)^2/(rods)^3", (w * T)**2 / (rr / aB)**3)
Tfix = 2 * sp.pi * sp.sqrt((n * aB)**3 / (G * Mt))
same("D2-04", "period in ticks at fixed radius in rods (for comparison, not the drift law)", w * Tfix)
# eccentricity as a function of J and J_r (algebraic identity only; it does not test adiabatic invariance): radial action of the Kepler problem, J_r = -J + k sqrt(mu/(-2E)) (standard result, source not opened)
Jr, k = sp.symbols("J_r k", positive=True)
E = -mu * k**2 / (2 * (Jr + J)**2)
assert sp.simplify(1 + 2 * E * J**2 / (mu * k**2) - (1 - J**2 / (Jr + J)**2)) == 0

# F05
f_of = lambda A, B: B * v / (A * L + B * v)
a1, b1, a2, b2 = sp.symbols("a1 b1 a2 b2", positive=True)
FA, FB = f_of(a1, b1), f_of(a2, b2)
assert sp.simplify(v * sp.diff(sp.log(a1 * L + b1 * v), v) - FA) == 0
eta = (FA - FB) * beta
got = response(eta)
assert sp.simplify(got[0] - (1 - FA - FB)) == 0 and sp.simplify(got[1] + (1 - FA - FB)) == 0 and got[2] == 0
row = CARDS["D2-05"]["responses"][0]
assert sp.sympify(row["v"]) == 1 - fA - fB and sp.sympify(row["L"]) == -1 + fA + fB and row["M"] == row["dim"] == "0"
h, nR = sp.symbols("h n_R", positive=True)
t = sp.sqrt(2 * h * aB / (G * N1 * mp / (nR * aB)**2))
same("D2-05", "fall time in clock ticks, height and source radius in rods", w * t)

# Negative controls
assert response((w * T))[2] != response(w * Tfix)[2]          # fixed radius is not fixed angular momentum
assert sum(response(1 / M**2)) != sum(response(1 / M))        # G ~ 1/M would break the mass dimension -2
assert sp.simplify(response(z)[0]) != 0                       # z is not scale free at fixed nucleon number and rods
assert sp.simplify((zk(Kj) - zk(Kk)).subs(Kj, Kk)) == 0       # one kind of clock: no anomaly from composition
assert sp.simplify(eta.subs({a2: a1, b2: b1})) == 0
print("PASS R300")
