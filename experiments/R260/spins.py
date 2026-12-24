"""Small exact spin operators (sparse, rational). Shared by F02 and F04."""
from fractions import Fraction as Fr
from itertools import product

# states are tuples of bits, 1 = up
def states(N):
    return list(product((0, 1), repeat=N))

def heisenberg(psi, bonds):
    """H0 = -sum_bonds J S_i.S_j applied to psi (dict state -> amplitude)."""
    out = {}
    for s, amp in psi.items():
        for i, j, J in bonds:
            sz = Fr(1, 4) if s[i] == s[j] else Fr(-1, 4)
            out[s] = out.get(s, 0) - J*sz*amp
            if s[i] != s[j]:
                t = list(s)
                t[i], t[j] = t[j], t[i]
                t = tuple(t)
                out[t] = out.get(t, 0) - J*Fr(1, 2)*amp
    return {s: a for s, a in out.items() if a != 0}
