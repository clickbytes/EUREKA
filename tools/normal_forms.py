"""Reviewed translations only. Registry strings never enter a symbolic parser."""
import math

import sympy as sp

ROOT = "P001/F02"
NORMAL_ROOT = "P001/D01"
COMPETING = "P001/F03"
SHARE = "P022/F03"
SNAPSHOTS = {
    ROOT: ("sqrt(U**2+(p*c)**2)", "positive branch"),
    NORMAL_ROOT: ("f(z)=sqrt(1+z**2)", "all real z"),
    COMPETING: ("U*(1+log(cosh(z)))", "a=1"),
    SHARE: ("f=1+(sqrt(1+(1-b)² z²)-1)/(1-b)", "Conditional observed-rate norm, b in [0,1), f(0)=1, f′(0)=0, f″>0."),
}
z, p = sp.symbols("z p", real=True)
U, c = sp.symbols("U c", positive=True)
b = sp.Symbol("b", real=True)
ENERGY = (1, 2, -2)
SCALAR = (0, 0, 0)


def dimension(expr):
    """Infer mass, length and time exponents for this adapter vocabulary."""
    if expr.is_number:
        return SCALAR
    if expr.is_Symbol:
        return {U: ENERGY, c: (0, 1, -1), p: (1, 1, -1), z: SCALAR, b: SCALAR}[expr]
    if expr.is_Pow and expr.exp.is_Rational:
        return tuple(x * expr.exp for x in dimension(expr.base))
    parts = [dimension(arg) for arg in expr.args]
    if expr.is_Mul:
        return tuple(map(sum, zip(*parts)))
    if expr.is_Add and len(set(parts)) == 1:
        return parts[0]
    if expr.func in (sp.log, sp.cosh) and parts == [SCALAR]:
        return SCALAR
    raise ValueError(f"Invalid dimensions or unsupported operation in {expr}")


def form(key, node):
    if key not in SNAPSHOTS or (node.get("expression"), node.get("domain")) != SNAPSHOTS[key]:
        return None
    raw = {
        ROOT: sp.sqrt(U**2 + (p*c)**2),
        NORMAL_ROOT: sp.sqrt(1 + z**2),
        COMPETING: U * (1 + sp.log(sp.cosh(z))),
        SHARE: 1 + (sp.sqrt(1 + (1-b)**2*z**2) - 1)/(1-b),
    }[key]
    units = dimension(raw)
    normalized = raw.subs(p, z*U/c)
    if units == ENERGY:
        normalized = sp.simplify(normalized / U)
    if dimension(normalized) != SCALAR:
        raise ValueError("Normalization failed")
    return units, normalized


def describe(key, node):
    mapped = form(key, node)
    if mapped is None:
        return {}
    units, expr = mapped
    # Compare independent evaluations, including a nonzero share.
    value = float(expr.subs({z: 2, b: sp.Rational(1, 2)}))
    expected = {ROOT: math.hypot(1, 2), NORMAL_ROOT: math.hypot(1, 2),
                COMPETING: 1 + math.log(math.cosh(2)), SHARE: 2*math.sqrt(2)-1}[key]
    slope = sp.limit(expr/z, z, sp.oo)
    if key == SHARE:
        # The registry restricts k=1-b to positive values.
        k = sp.Symbol("k", positive=True)
        slope = sp.simplify(sp.limit(expr.subs(b, 1-k)/z, z, sp.oo))
    return dict(units="J" if units == ENERGY else "1", normalized=str(expr),
                mapping="z=pc/U, U,c positive. Divide energies by U.",
                limits={"rest": str(expr.subs(z, 0)),
                        "positive_asymptotic_slope": str(slope)},
                numerical_check=dict(z=2, b=0.5 if key == SHARE else None, value=value,
                                     expected=expected, passed=math.isclose(
                                         value, expected, rel_tol=1e-12, abs_tol=1e-12)))


def compare(left, right, nodes, normalize=False, zero_share=False):
    a = form(left, nodes[left])
    d = form(right, nodes[right])
    if a is None or d is None:
        return dict(status="unknown", reason="Missing translation or registry drift")
    if a[0] != d[0] and not normalize:
        return dict(status="incompatible", reason="Raw energy and dimensionless factor differ in units")
    if zero_share and SHARE not in (left, right):
        raise ValueError("The pair has no share parameter")
    residual = a[1] - d[1]
    if zero_share:
        residual = residual.subs(b, 0)
    residual = sp.simplify(residual)
    result = dict(residual=str(residual), convention="left minus right, energy divided by U",
                  domain="real z=pc/U, positive U,c, fixed state, common scale",
                  share="b=0" if zero_share else "0<=b<1 where present")
    if SHARE in (left, right):
        result["premise_change"] = "P022/F03 replaces g by b+(1-b)g in the norm. P001/D01 is a comparison parent."
    if residual == 0:
        return dict(result, status="equivalent")
    # Search a finite grid. A numerical discrepancy needs an independent symbolic certificate.
    probe = residual.subs(b, sp.Rational(1, 2))
    grid = {str(x): float(probe.subs(z, x)) for x in (0, sp.Rational(1, 2), 1, 2, 4)}
    for order in (2, 4, 6):
        coefficient = sp.diff(probe, z, order).subs(z, 0) / sp.factorial(order)
        if coefficient.is_zero is False and abs(grid["2"]) > 1e-12:
            return dict(result, status="witness", grid=grid, probe_share="1/2 if free",
                        certificate=f"Taylor coefficient of z^{order} at zero is {coefficient}")
    return dict(result, status="unknown", grid=grid)
