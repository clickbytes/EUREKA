"""Exact helpers for R250. ln of a positive rational is a linear form in ln(prime)."""
from sympy import Rational as R, Symbol, factorint, expand, log, N

def ln(q):
    q = R(q)
    assert q > 0
    return (sum(e * Symbol(f"L{p}") for p, e in factorint(q.p).items())
            - sum(e * Symbol(f"L{p}") for p, e in factorint(q.q).items()))

def val(expr):
    """Numerical value at 50 digits, used only for strict inequalities."""
    expr = expand(expr)
    return N(expr.subs({s: log(int(s.name[1:])) for s in expr.free_symbols}), 50)

def zero(expr):
    return expand(expr) == 0

def H(ps):
    return expand(-sum(R(p) * ln(p) for p in ps if p))

def D(p, q):
    return expand(sum(R(a) * (ln(a) - ln(b)) for a, b in zip(p, q) if a))

def bern(p):
    return [1 - R(p), R(p)]

def marg(P, i):
    """Marginal of a dict {tuple: prob} on coordinate i (int) or coordinates (tuple)."""
    idx = (i,) if isinstance(i, int) else i
    out = {}
    for x, v in P.items():
        k = tuple(x[j] for j in idx)
        out[k] = out.get(k, 0) + v
    return out
