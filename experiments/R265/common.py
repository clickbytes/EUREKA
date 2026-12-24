"""Shared exact helpers for R265 (no shared live files are read)."""
import sympy as sp

def avg(expr, n):
    """Average of a polynomial in the unit vector n over the sphere S^(D-1)."""
    D = len(n)
    total = sp.S(0)
    for powers, coeff in sp.Poly(sp.expand(expr), *n).terms():
        if any(p % 2 for p in powers):
            continue
        num = sp.S(1)
        for p in powers:
            num *= sp.factorial2(p - 1) if p else 1
        den = sp.S(1)
        for k in range(sum(powers) // 2):
            den *= D + 2 * k
        total += coeff * num / den
    return sp.factor(total)

def symmetric(name, D=3):
    s = {(i, j): sp.Symbol(f"{name}{i}{j}", real=True) for i in range(D) for j in range(i, D)}
    return sp.Matrix(D, D, lambda i, j: s[(min(i, j), max(i, j))])

def traceless(name, D=3):
    m = symmetric(name, D)
    m[D-1, D-1] = -sum(m[i, i] for i in range(D-1))
    return m

def norm2(m):
    return sum(x**2 for x in m)

def amplitude(S, n, alpha, beta=1):
    """N = T_mn T^mn - alpha |T|^2 for a conserved long-wavelength source
    with spatial integral S, direction n and speed ratio beta of the wave."""
    D = len(n)
    nv = sp.Matrix(n)
    nSn = (nv.T * S * nv)[0]
    mom = beta * S * nv                      # T_0j
    rho = beta**2 * nSn                      # T_00
    trace = -rho + S.trace()
    return norm2(S) - 2 * sum(x**2 for x in mom) + rho**2 - alpha * trace**2
