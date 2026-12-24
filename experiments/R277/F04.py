"""R277 F04: exact checks of the mode facts and of the mixed-statistics field."""
import sympy as sp

b, e = sp.symbols("beta epsilon", real=True)
x = sp.exp(b * e)
# fermion mode: two-by-two KMS
assert sp.simplify((1 / (x + 1)) - sp.exp(-b * e) * (1 - 1 / (x + 1))) == 0
# boson KMS n = e^{-b e}(n+1)
assert sp.simplify(1 / (x - 1) - sp.exp(-b * e) * (1 / (x - 1) + 1)) == 0
assert (1 / (x - 1)).subs({b: 1, e: -2}) < 0
assert 0 < (1 / (x + 1)).subs({b: 1, e: -2}) < 1

# classical mode: reversed or indefinite form is not positive definite
assert sp.diag(1, 1).is_positive_definite
assert not sp.diag(-1, -1).is_positive_definite and not sp.diag(1, -1).is_positive_definite


def act(state, mode, create, fermi):
    """state: {occupation tuple: amplitude}; modes in `fermi` anticommute among themselves."""
    out = {}
    for occ, amp in state.items():
        n = occ[mode]
        if mode in fermi:
            if n == (1 if create else 0):
                continue
            sign = (-1) ** sum(occ[m] for m in fermi if m < mode)
            fac = sign
        else:
            if not create and n == 0:
                continue
            fac = sp.sqrt(n + 1) if create else sp.sqrt(n)
        new = list(occ); new[mode] += 1 if create else -1
        out[tuple(new)] = out.get(tuple(new), 0) + fac * amp
    return out


def rho(state, u, fermi):
    """psi^dagger psi with psi = sum_i u_i a_i."""
    out = {}
    for j in range(3):
        low = act(state, j, False, fermi)
        for i in range(3):
            for k, a in act(low, i, True, fermi).items():
                out[k] = out.get(k, 0) + u[i] * u[j] * a
    return out


def comm(state, ux, uy, fermi):
    a = rho(rho(state, uy, fermi), ux, fermi)
    c = rho(rho(state, ux, fermi), uy, fermi)
    return {k: sp.simplify(a.get(k, 0) - c.get(k, 0)) for k in set(a) | set(c)
            if sp.simplify(a.get(k, 0) - c.get(k, 0)) != 0}


ux, uy = (1, 1, 1), (1, -2, 1)            # kernel ux.uy = 0: "spacelike"
assert sum(p * q for p, q in zip(ux, uy)) == 0
two_c = {(0, 1, 1): 1}                    # modes: 0 = a, 1 and 2 = c
mixed = comm(two_c, ux, uy, fermi=(1, 2))  # a boson, c fermion
assert mixed.get((2, 0, 0), 0) != 0
# coefficient 2(M11^x M12^y - M12^x M11^y) times sqrt(2) from a^dag^2
M = lambda u, j: u[0] * u[j]
coef = 2 * (M(ux, 1) * M(uy, 2) - M(ux, 2) * M(uy, 1))
assert sp.simplify(abs(mixed[(2, 0, 0)]) - abs(coef) * sp.sqrt(2)) == 0
# negative controls: equal statistics give a vanishing commutator
assert comm({(0, 1, 1): 1}, ux, uy, fermi=(0, 1, 2)) == {}
assert comm({(0, 1, 1): 1}, ux, uy, fermi=()) == {}

# FR06 countermodel: uniform field, lambda<0 sends the potential energy to -infinity
a = sp.symbols("a", positive=True)
assert sp.limit(-a**4 / 4, a, sp.oo) == -sp.oo
print("PASS R277 F04")
