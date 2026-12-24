"""Shared exact kinematics for R279. Metric (-,+,+,+), hbar = c = 1."""
import sympy as sp

eta = sp.diag(-1, 1, 1, 1)


def dot(a, b):
    return (a.T * eta * b)[0]


def V(*x):
    return sp.Matrix([sp.sympify(v) for v in x])


# elastic a+b -> a+b, masses 12 and 15/4, |p| = 5
PA, PB = V(13, 5, 0, 0), V(sp.Rational(25, 4), -5, 0, 0)
PA2, PB2 = V(13, 3, 4, 0), V(sp.Rational(25, 4), -3, -4, 0)
ELASTIC = [(-1, PA), (-1, PB), (1, PA2), (1, PB2)]
assert PA + PB == PA2 + PB2
assert dot(PA, PA) == dot(PA2, PA2) == -144 and dot(PB, PB) == dot(PB2, PB2)


def proj(p, q, u):
    """Pi_u p = p - u (p.q)/(u.q); identically q-transverse."""
    return p - u * dot(p, q) / dot(u, q)
