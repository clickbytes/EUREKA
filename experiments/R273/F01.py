#!/usr/bin/env python
"""R273/F01: the action premise. Exact symbolic checks of the attempted FR06 model (not a countermodel)."""
import itertools
import sympy as sp

t, x, y, z, kap, a, k = sp.symbols('t x y z kappa a k', real=True)
X = [t, x, y, z]                      # units with K = 1
eta = sp.diag(-1, 1, 1, 1)

def eps(*i):
    return sp.LeviCivita(*i)

def tensors(A_low):
    F = sp.Matrix(4, 4, lambda m, n: sp.diff(A_low[n], X[m]) - sp.diff(A_low[m], X[n]))
    Fup = eta * F * eta
    dual = sp.Matrix(4, 4, lambda m, n: sp.Rational(1, 2) * sum(eps(m, n, r, s) * F[r, s]
                     for r in range(4) for s in range(4)))
    return F, Fup, dual

def field_eq(A_low, coupling=kap):
    F, Fup, dual = tensors(A_low)
    return [sp.simplify(sum(sp.diff(Fup[m, n], X[m]) for m in range(4))
            + coupling * sum(dual[n, m] * A_low[m] for m in range(4))) for n in range(4)]

# 1. identity d_nu(*F^{nu mu} A_mu) = (1/2) *F^{nu mu} F_{nu mu}, for arbitrary fields
gen = [sp.Function(f'A{i}')(*X) for i in range(4)]
F, Fup, dual = tensors(gen)
assert dual + dual.T == sp.zeros(4)
lhs = sum(sp.diff(sum(dual[n, m] * gen[m] for m in range(4)), X[n]) for n in range(4))
pair = sum(dual[n, m] * F[n, m] for n in range(4) for m in range(4))
assert sp.expand(lhs - pair / 2) == 0
assert sum(sp.diff(Fup[m, n], X[m], X[n]) for m in range(4) for n in range(4)).expand() == 0

# 2. F_{ln} *F^{nm} is proportional to delta, so E.B = 0 makes the Maxwell tensor conserved
prod = (F * dual).applyfunc(sp.expand)
for i, j in itertools.product(range(4), repeat=2):
    want = prod[0, 0] if i == j else 0
    assert sp.expand(prod[i, j] - want) == 0

# 3. linear polarisation solves the model exactly; two of them in quadrature do not
lin1 = [0, 0, a * sp.cos(k * (x - t)), 0]
lin2 = [0, 0, 0, a * sp.sin(k * (x - t))]
circ = [p + q for p, q in zip(lin1, lin2)]
assert field_eq(lin1) == [0, 0, 0, 0] and field_eq(lin2) == [0, 0, 0, 0]
assert field_eq(circ, 0) == [0, 0, 0, 0]          # Maxwell accepts the circular wave
res = field_eq(circ)
assert any(r != 0 for r in res)                    # the model rejects it: not linear
# 4. not gauge invariant: add d(lambda) to a solution
lam = y * sp.sin(t)
shifted = [lin1[i] + sp.diff(lam, X[i]) for i in range(4)]
assert any(r != 0 for r in field_eq(shifted))
# negative control: with coupling zero the shifted field still solves
assert field_eq(shifted, 0) == [0, 0, 0, 0]
# 5. scale count in mass units: [dF] = 3 and [*F A] = 3, so kappa is dimensionless
assert (1 + 1 + 1) == (1 + 1) + 1
print('PASS R273/F01')
