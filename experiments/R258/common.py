"""Exact Hilbert transform of rational functions (residues). Used by F01-F05."""
import sympy as sp

x = sp.symbols("x", real=True)
w = sp.symbols("w", real=True)
z = sp.symbols("z")


def hilbert(r):
    """H[r](w) = (1/pi) P int r(x)/(x-w) dx for rational r(x) that decays, simple real poles allowed."""
    num, den = sp.fraction(sp.cancel(sp.together(r.subs(x, z))))
    assert sp.degree(num, z) < sp.degree(den, z), "needs decay"
    roots = sp.roots(sp.Poly(den, z))
    assert sum(roots.values()) == sp.degree(den, z), "poles not found exactly"
    total = sp.I * r.subs(x, w)
    for a, mult in roots.items():
        real = sp.im(a) == 0
        if real:
            assert mult == 1
        if real or sp.im(a) > 0:
            f = num / den / (z - w)
            res = sp.limit(sp.diff(sp.cancel(f * (z - a) ** mult), z, mult - 1), z, a) / sp.factorial(mult - 1)
            total += (sp.I if real else 2 * sp.I) * res
    return sp.simplify(sp.together(total))


def parts(chi):
    """Real and imaginary parts on the real axis of a rational chi(x)."""
    c = sp.conjugate(chi)
    return sp.cancel((chi + c) / 2), sp.cancel((chi - c) / (2 * sp.I))


def zero(e):
    return sp.simplify(sp.cancel(sp.together(e))) == 0


def defects(chi, const=0, dc=0):
    """(Re chi - const - H[Im], Im chi - dc/w + H[Re - const]) at w."""
    re, im = parts(chi)
    return (sp.simplify((re - const).subs(x, w) - hilbert(im)),
            sp.simplify(im.subs(x, w) - dc / w + hilbert(re - const)))
