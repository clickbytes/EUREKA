"""Exact jet-space helpers for R239. Signature (-,+,+,+), c=1."""
import itertools
import sympy as sp
from sympy.combinatorics import Permutation

ETA = [-1, 1, 1, 1]
_REG = {}   # symbol -> (name, derivative indices)
_SYM = {}


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def u(name, d=()):
    """Jet coordinate: field component `name` differentiated along `d`."""
    key = (name, tuple(sorted(d)))
    if key not in _SYM:
        s = sp.Symbol(f"{name}_" + "".join(map(str, key[1])))
        _SYM[key] = s
        _REG[s] = key
    return _SYM[key]


def _terms(expr):
    return sp.Add.make_args(sp.expand(expr))


def D(expr, mu):
    """Total derivative along coordinate mu (index down), term by term."""
    out = []
    for term in _terms(expr):
        coeff, powers = 1, []
        for f in sp.Mul.make_args(term):
            base, exp = f.as_base_exp()
            if base in _REG:
                powers.append((base, exp))
            else:
                coeff *= f
        for i, (s, n) in enumerate(powers):
            name, d = _REG[s]
            rest = [b**e for j, (b, e) in enumerate(powers) if j != i]
            out.append(sp.Mul(coeff, n, s**(n - 1), u(name, d + (mu,)), *rest))
    return sp.Add(*out)


def euler(L, name):
    """Euler-Lagrange derivative of L with respect to the field `name`."""
    parts = {}
    for term in _terms(L):
        for f in sp.Mul.make_args(term):
            s, n = f.as_base_exp()
            if s in _REG and _REG[s][0] == name:
                parts.setdefault(s, []).append(n * term / s)
    out = []
    for s, ts in parts.items():
        t = sp.Add(*ts)
        for mu in _REG[s][1]:
            t = -D(t, mu)
        out.append(t)
    return sp.expand(sp.Add(*out))


def A(a, mu):
    return u(f"A{a}{mu}")


def dA(a, mu, nu):
    """d_mu A^a_nu."""
    return u(f"A{a}{nu}", (mu,))


def lam(a, d=()):
    return u(f"L{a}", d)


def Fab(a, m, n):
    return dA(a, m, n) - dA(a, n, m)


def eps(*i):
    return sp.LeviCivita(*i)


def contract2(x, y):
    """X_mn Y^mn for index-down arrays given as functions."""
    return sum(ETA[m] * ETA[n] * x(m, n) * y(m, n)
               for m in range(4) for n in range(4) if m != n)


def linear_equations(exprs, unknowns):
    """All coefficients of the jet monomials, as linear equations."""
    eqs = []
    for e in exprs:
        e = sp.expand(e)
        if e == 0:
            continue
        gens = sorted((s for s in e.free_symbols if s in _REG), key=str)
        eqs += sp.Poly(e, *gens).coeffs()
    return eqs


def perm_sign(p):
    return Permutation(list(p)).signature()


def antisym_tensor(n, rank, values):
    """Totally antisymmetric tensor from {sorted index tuple: value}."""
    T = {}
    for idx, v in values.items():
        for p in itertools.permutations(range(rank)):
            T[tuple(idx[i] for i in p)] = perm_sign(p) * v
    return T
