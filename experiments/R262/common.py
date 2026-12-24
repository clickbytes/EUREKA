"""Exact periodic fields: {wavevector: coefficient}. r enters through z_j = exp(i r_j)."""
import sympy as sp


def z(d):
    return sp.symbols(f"z1:{d + 1}")


def add(*fs):
    out = {}
    for f in fs:
        for k, v in f.items():
            out[k] = sp.expand(out.get(k, 0) + v)
    return out


def mul(f, g, c=1):
    out = {}
    for k, a in f.items():
        for l, b in g.items():
            m = tuple(x + y for x, y in zip(k, l))
            out[m] = out.get(m, 0) + c*a*b
    return {k: sp.expand(v) for k, v in out.items()}


def dx(f, j):
    return {k: sp.I*k[j]*v for k, v in f.items()}


def shift(f, d):
    zs = z(d)
    return {k: v*sp.prod([zs[j]**k[j] for j in range(d)]) for k, v in f.items()}


def mean(f, d):
    return sp.expand(f.get((0,)*d, 0))


def dr(e, j, d):
    zj = z(d)[j]
    return sp.expand(sp.I*zj*sp.diff(e, zj))


def field(modes, d):
    """Real field from modes [(k, amplitude vector)]."""
    u = [{} for _ in range(d)]
    for k, a in modes:
        mk = tuple(-x for x in k)
        for i in range(d):
            u[i] = add(u[i], {k: a[i]}, {mk: sp.conjugate(a[i])})
    return u
