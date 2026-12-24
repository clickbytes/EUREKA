"""Exact curvature of a metric, signature (-,+,...)."""
import sympy as sp


def curvature(g, x):
    n = len(x)
    gi = sp.simplify(g.inv())
    G = [[[sum(gi[a, d] * (sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d]))
               for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    Rm = {}
    for a in range(n):
        for b in range(n):
            for c in range(n):
                for d in range(n):
                    v = sp.diff(G[a][b][d], x[c]) - sp.diff(G[a][b][c], x[d]) + sum(
                        G[a][c][e] * G[e][b][d] - G[a][d][e] * G[e][b][c] for e in range(n))
                    v = sp.simplify(v)
                    if v != 0:
                        Rm[a, b, c, d] = v
    Ric = sp.Matrix(n, n, lambda b, d: sp.simplify(sum(Rm.get((a, b, a, d), 0) for a in range(n))))
    R = sp.simplify(sum(gi[a, b] * Ric[a, b] for a in range(n) for b in range(n)))
    return gi, G, Rm, Ric, R
