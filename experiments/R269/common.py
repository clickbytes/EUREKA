"""Exact momentum-space forms for R269. Signature (-,+,+,+); x^0 = t (c = 1).

A plane-wave amplitude e gives the quadratic form of the Lagrangian:
partial_mu -> i k_mu on the field, -i k_mu on its conjugate.
"""
import sympy as sp

eta = sp.diag(-1, 1, 1, 1)
a, b, c, d, mu1, mu2 = sp.symbols("a b c d mu1 mu2", real=True)
w, k = sp.symbols("omega k", real=True)


def k_low(omega, kz):
    return sp.Matrix([-omega, 0, 0, kz])


def tensor_form(e, omega, kz, a=a, b=b, c=c, d=d, mu1=mu1, mu2=mu2):
    """a T1 + b T2 + c T3 + d T4 - mu1/2 h.h - mu2/2 (tr h)^2 on amplitude e (lower indices)."""
    kd = k_low(omega, kz)
    ku = eta * kd
    k2 = (ku.T * kd)[0]
    ec = e.conjugate()
    norm = sum((ec.multiply_elementwise(eta * e * eta))[i] for i in range(16))
    tr = sum(eta[i, i] * e[i, i] for i in range(4))
    trc = sp.conjugate(tr)
    v = e.T * ku      # k^mu e_{mu nu}
    vc = ec.T * ku
    t1 = k2 * norm
    t2 = (vc.T * eta * v)[0]
    t3 = ((vc.T * ku)[0] * tr + (v.T * ku)[0] * trc) / 2
    t4 = k2 * trc * tr
    return sp.expand(a * t1 + b * t2 + c * t3 + d * t4 - mu1 * norm / 2 - mu2 * trc * tr / 2)


def hermitian_matrix(basis, form):
    """Matrix M with form(sum x_i B_i) = x^dagger M x."""
    n = len(basis)
    xs = sp.symbols(f"x0:{n}")
    e = sp.zeros(4, 4)
    for x, B in zip(xs, basis):
        e += x * B
    q = form(e)
    cj = [sp.conjugate(x) for x in xs]
    return sp.Matrix(n, n, lambda i, j: sp.expand(q).coeff(cj[i]).coeff(xs[j]))


def sym(i, j, val=1):
    m = sp.zeros(4, 4)
    m[i, j] += val
    if i != j:
        m[j, i] += val
    return m
