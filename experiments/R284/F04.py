"""R284 F04: products of constants and countermodels."""
import sympy as sp

eJ, eH, hJ, hH, h, e, d, V, W = sp.symbols('e_J e_H h_J h_H h e delta V W', positive=True)
C, Ne = sp.symbols('C N_e', positive=True)
KJ = Ne * eJ / hJ
RH = hH / (C * eH**2)
P = KJ**2 * C * RH
one = {Ne: 2, eJ: e, eH: e, hJ: h, hH: h}
assert sp.simplify(P.subs(one)) == 4 / h
assert sp.simplify(P.subs({**one, Ne: 4})) == 16 / h
assert sp.simplify(P.subs({**one, eH: (1 + d) * e}) - 4 / (h * (1 + d)**2)) == 0
assert sp.simplify(P.subs({**one, hH: 2 * h})) != 4 / h

# junction-light exchange: angular frequency w = qV/lamJ, quantum lamG*w per n pairs
q, lJ, lG, w = sp.symbols('q lambda_J lambda_G omega', positive=True)
drive = q * V / lJ


def solve(n, cross, conserve=1):
    return sp.solve(sp.Eq(conserve * (n * q * V - cross), lG * drive), lG)[0]


assert solve(1, 0) == lJ
k = sp.symbols('k', positive=True, integer=True)
assert sp.solve(sp.Eq(k * q * V, lG * k * drive), lG) == [lJ]        # resonance: CNT not needed
kap = sp.symbols('kappa', positive=True)                             # Hall flux coupling (MCP)
Pk = KJ**2 * C * hH / (C * eH**2 * (1 + kap))
assert sp.simplify(Pk.subs(one) - 4 / (h * (1 + kap))) == 0
assert sp.simplify(solve(1, W) - lJ) != 0                           # no ADE
assert sp.simplify(solve(1, 0, 2) - 2 * lJ) == 0                    # no CON (factor lost)

# triangle and Kibble identities
Q, fp, fJ, n, n2, f2, K, R = sp.symbols('Q f_p f_J n n2 f2 K_J R_K', positive=True)
sol = sp.solve(sp.Eq(Q * fp, (n * fJ / K) / (R / C)), Q)[0]
assert sp.simplify(K * R * sol - n * fJ * C / fp) == 0
assert sp.simplify((K * R * e).subs({K: 2 * e / h, R: h / e**2})) == 2
assert h not in sp.simplify((K * R * Q).subs({K: 2 * e / h, R: h / e**2})).free_symbols   # h cancels
power = (n * fJ / K) * (n2 * f2 / K / (R / C))
hx = 4 / (K**2 * R)
assert sp.simplify(power - hx * n * fJ * n2 * f2 * C / 4) == 0
assert sp.simplify(hx.subs({K: 2 * e / h, R: h / e**2}) - h) == 0
print('F04 ok')
