"""Shared exact helpers for R229 checks."""
import sympy as sp


def christoffel(g, x):
    gi = sp.simplify(g.inv())
    n = len(x)
    return gi, [[[sp.simplify(sum(gi[a, d] * (sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d])) for d in range(n)) / 2)
                  for c in range(n)] for b in range(n)] for a in range(n)]


def ricci(g, x):
    gi, G = christoffel(g, x)
    n = len(x)
    R = sp.zeros(n, n)
    for b in range(n):
        for c in range(n):
            R[b, c] = sp.simplify(sum(sp.diff(G[a][b][c], x[a]) - sp.diff(G[a][b][a], x[c])
                                      + sum(G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a] for d in range(n))
                                      for a in range(n)))
    return gi, R


def scalar_curvature(g, x):
    gi, R = ricci(g, x)
    return sp.simplify(sum(gi[i, j] * R[i, j] for i in range(len(x)) for j in range(len(x))))


def zero(e):
    return sp.simplify(sp.expand(sp.simplify(e))) == 0
