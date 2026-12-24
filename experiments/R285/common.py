"""Exact helpers for R285. q = exp(-beta*unit) is rational, energies are integers."""
from itertools import permutations

import sympy as sp

R = sp.Rational


def Z(q, E):
    return sum(q**e for e in E)


def thermal(q, E):
    return [q**e / Z(q, E) for e in E]


def diag(v):
    return sp.diag(*v)


def perm(p):
    """Unitary that sends level n to level p[n]."""
    n = len(p)
    return sp.Matrix(n, n, lambda m, k: int(p[k] == m))


def swaps_and_perms(n):
    return [perm(p) for p in permutations(range(n))]


def rot(n, i, j, c=R(3, 5), s=R(4, 5)):
    U = sp.eye(n)
    U[i, i] = U[j, j] = c
    U[i, j], U[j, i] = -s, s
    return U


def channel(kraus, X):
    out = sp.zeros(kraus[0].rows, X.cols)
    for K in kraus:
        out += K * X * K.H
    return out


def is_tp(kraus):
    return sp.simplify(sum((K.H * K for K in kraus), sp.zeros(kraus[0].cols)) - sp.eye(kraus[0].cols)).is_zero_matrix


def trans(kraus):
    """T[m, n] = <m| Phi(|n><n|) |m> in the energy bases."""
    N = kraus[0].rows
    return sp.Matrix(N, N, lambda m, n: sp.simplify(sum(K[m, n] * sp.conjugate(K[m, n]) for K in kraus)))


def mean_exp(q, p, T, E0, E1):
    """<exp(-beta W)> with W = E1[m] - E0[n]."""
    return sp.simplify(sum(p[n] * T[m, n] * q**(E1[m] - E0[n]) for n in range(len(E0)) for m in range(len(E1))))


def mean_W(p, T, E0, E1):
    return sp.simplify(sum(p[n] * T[m, n] * (E1[m] - E0[n]) for n in range(len(E0)) for m in range(len(E1))))


def dist(p, T, E0, E1):
    """Work distribution {w: probability}."""
    out = {}
    for n in range(len(E0)):
        for m in range(len(E1)):
            w = E1[m] - E0[n]
            out[w] = sp.simplify(out.get(w, 0) + p[n] * T[m, n])
    return {w: v for w, v in out.items() if v != 0}
