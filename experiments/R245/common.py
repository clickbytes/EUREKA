"""Exact curvature helpers for R245. No external files are read."""
import sympy as sp


def curvature(g, x):
    """Christoffel symbols, Riemann R^a_{bcd}, Ricci R_bd and scalar R."""
    n = len(x)
    gi = g.inv()
    Gam = [[[sp.simplify(sum(gi[a, d] * (sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b])
             - sp.diff(g[b, c], x[d])) for d in range(n)) / 2)
             for c in range(n)] for b in range(n)] for a in range(n)]
    Riem = {}
    for a in range(n):
        for b in range(n):
            for c in range(n):
                for d in range(n):
                    v = (sp.diff(Gam[a][b][d], x[c]) - sp.diff(Gam[a][b][c], x[d])
                         + sum(Gam[a][c][e] * Gam[e][b][d] - Gam[a][d][e] * Gam[e][b][c]
                               for e in range(n)))
                    Riem[a, b, c, d] = sp.simplify(v)
    Ric = sp.Matrix(n, n, lambda b, d: sp.simplify(sum(Riem[a, b, a, d] for a in range(n))))
    R = sp.simplify(sum(gi[b, d] * Ric[b, d] for b in range(n) for d in range(n)))
    return Gam, Riem, Ric, R


def zero(e):
    d = sp.simplify(e)
    if d != 0:
        d = sp.simplify(d.rewrite(sp.exp))
    assert d == 0, d


def nonzero(e):
    assert sp.simplify(e) != 0, "negative control failed"
