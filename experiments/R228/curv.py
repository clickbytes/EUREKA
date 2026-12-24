"""Small exact curvature helpers for R228. Sign: (-+++), R > 0 for de Sitter."""
import sympy as sp


def riemann(g, x):
    """Return (Riemann R^a_bcd, Ricci, R, inverse) of the metric matrix g in coordinates x."""
    n = len(x)
    gi = g.inv()
    G = [[[sum(gi[a, d] * (sp.diff(g[d, c], x[b]) + sp.diff(g[d, b], x[c]) - sp.diff(g[b, c], x[d]))
               for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    R = {}
    for a in range(n):
        for b in range(n):
            for c in range(n):
                for d in range(n):
                    R[a, b, c, d] = sp.simplify(
                        sp.diff(G[a][b][d], x[c]) - sp.diff(G[a][b][c], x[d])
                        + sum(G[a][c][e] * G[e][b][d] - G[a][d][e] * G[e][b][c] for e in range(n)))
    Ric = sp.Matrix(n, n, lambda b, d: sp.simplify(sum(R[a, b, a, d] for a in range(n))))
    S = sp.simplify(sum(gi[a, b] * Ric[a, b] for a in range(n) for b in range(n)))
    return R, Ric, S, gi


def static_weak():
    """Linearized Ricci tensor of ds^2 = -(1+2 e Phi)dt^2 + (1-2 e Psi)dx^2 (c = 1), from the metric."""
    t, X, Y, Z, e = sp.symbols("t X Y Z e")
    x = [t, X, Y, Z]
    Phi = sp.Function("Phi")(X, Y, Z)
    Psi = sp.Function("Psi")(X, Y, Z)
    g = [-(1 + 2 * e * Phi)] + [1 - 2 * e * Psi] * 3
    eta = [-1, 1, 1, 1]
    # first-order Christoffel symbols of g = eta + e h
    h = lambda a, b: sp.diff(g[a], e) if a == b else sp.S.Zero
    Gam = lambda a, b, c: eta[a] * (sp.diff(h(a, c), x[b]) + sp.diff(h(a, b), x[c]) - sp.diff(h(b, c), x[a])) / 2
    Ric = sp.Matrix(4, 4, lambda b, c: sp.expand(sum(sp.diff(Gam(a, b, c), x[a]) - sp.diff(Gam(a, b, a), x[c])
                                                     for a in range(4))))
    R = sp.expand(sum(eta[a] * Ric[a, a] for a in range(4)))
    G = sp.Matrix(4, 4, lambda a, b: sp.expand(Ric[a, b] - (eta[a] if a == b else 0) * R / 2))
    lap = lambda f: sum(sp.diff(f, v, 2) for v in (X, Y, Z))
    return (X, Y, Z), Phi, Psi, Ric, R, G, lap
