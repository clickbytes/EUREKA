"""Shared exact helpers for R226. Units with K=1, signature (-,+,+,+)."""
import itertools
import sympy as sp

ETA = sp.diag(-1, 1, 1, 1)
X = sp.symbols("t x y z", real=True)


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


def field(E, B):
    """Covariant F_mn from rest-frame E and B (F_i0=E_i, F_ij=eps_ijk B_k)."""
    F = sp.zeros(4)
    for i in range(3):
        F[i + 1, 0], F[0, i + 1] = E[i], -E[i]
    for (i, j, k) in itertools.permutations(range(3)):
        F[i + 1, j + 1] = sp.LeviCivita(i, j, k) * B[k]
    return F
