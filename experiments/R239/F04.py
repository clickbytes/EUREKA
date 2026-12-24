"""F04: exits. Each check shows which structure the alternative changes."""
import itertools
import sympy as sp
from common import *

R4 = range(4)
m = sp.Symbol("m", positive=True)
F = lambda a: (lambda i, j: Fab(a, i, j))
div = lambda E: sum(D(E[r], r) for r in R4)

# Proca: the free identity fails by m^2 div A
L = -contract2(F(0), F(0)) / 4 - m**2 * sum(ETA[i] * A(0, i)**2 for i in R4) / 2
E = [euler(L, f"A0{r}") for r in R4]
want = -m**2 * sum(ETA[r] * dA(0, r, r) for r in R4)
check(sp.expand(div(E) - want) == 0 and want != 0, "Proca identity")

# Born-Infeld keeps the identity: any function of F_mn
b = sp.Symbol("b", positive=True)
S = -contract2(F(0), F(0)) / 4
L = S + S**2 / b**2   # second term of the expansion
E = [euler(L, f"A0{r}") for r in R4]
check(sp.expand(div(E)) == 0, "identity of a function of F")

# theta term: invariant theta gives no field equation; a non-invariant one does
su2 = antisym_tensor(3, 3, {(0, 1, 2): 1})


def full(a, i, j):
    return Fab(a, i, j) + sum(v * A(q, i) * A(r, j) for (p, q, r), v in su2.items() if p == a)


def theta_term(th):
    return sp.expand(sum(th[a] * perm_sign(p) * full(a, p[0], p[1]) * full(a, p[2], p[3])
                         for a in range(3) for p in itertools.permutations(R4)))


keys = [f"A{a}{r}" for a in range(3) for r in R4]
L = theta_term((1, 1, 1))
check(all(euler(L, k) == 0 for k in keys), "invariant theta term is a divergence")
L = theta_term((1, 2, 3))
check(any(euler(L, k) != 0 for k in keys), "control: non-invariant theta has equations")

# Freedman-Townsend: B^F(A) + A.A/2 with F = dA + g A A in four dimensions
dB, dAv, g = sp.symbols("dB dA g")
sol = sp.solve([2 * dAv - 4,                # A^2 has dimension 4
                dB + (dAv + 1) - 4,         # B dA
                g + 2 * dAv - (dAv + 1)],   # g AA matches dA
               [dB, dAv, g])
check(sol[g] == -1, "coupling has dimension of length")
# equations without an action: D^mu F_mn = 0 for aff(1) still obeys D^n D^m F_mn = 0
fa = {(1, 0, 1): 1, (1, 1, 0): -1}


def Fa(a, i, j):
    return Fab(a, i, j) + sum(v * A(q, i) * A(r, j) for (p, q, r), v in fa.items() if p == a)


Eq = {(a, n): sum(ETA[mu] * (D(Fa(a, mu, n), mu)
                             + sum(v * A(q, mu) * Fa(r, mu, n) for (p, q, r), v in fa.items() if p == a))
                  for mu in R4) for a in range(2) for n in R4}
for a in range(2):
    N_a = sum(ETA[n] * (D(Eq[a, n], n) + sum(v * A(q, n) * Eq[r, n] for (p, q, r), v in fa.items() if p == a))
              for n in R4)
    check(sp.expand(N_a) == 0, "off-shell identity")
# control: without the covariant term the identity fails for the second field
check(sp.expand(sum(ETA[n] * D(Eq[1, n], n) for n in R4)) != 0, "control")
print("PASS F04")
