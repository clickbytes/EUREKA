"""F03: static space, constant scales, photon energy loss."""
import sympy as sp
from common import zero

s, S, L, T, w, c, hb, kB = sp.symbols('s S L T omega c hbar k_B', positive=True)  # s = 1+z

F_tl = L / (4 * sp.pi * S**2 * s)
F_ex = L / (4 * sp.pi * S**2 * s**2)          # description S/E, D_L = s*S
DL = lambda F: sp.sqrt(L / (4 * sp.pi * F))
DA_tl, DA_ex = S, S / s
assert zero(DL(F_tl) - S * sp.sqrt(s)) and zero(DL(F_ex) - S * s)
assert zero(DL(F_tl) / DA_tl - sp.sqrt(s)) and zero(DL(F_ex) / DA_ex - s**2)
A = sp.symbols('A', positive=True)
SB = lambda F, DA: sp.simplify(F / (A / DA**2) / (L / (4 * sp.pi * A)))
assert zero(SB(F_tl, DA_tl) - 1 / s) and zero(SB(F_ex, DA_ex) - s**-4)

# spectrum: number-conserving map omega -> omega/s at fixed volume
n0 = lambda om: 1 / (sp.exp(hb * om / (kB * T)) - 1)
n_tl = s**3 * n0(s * w)
# number in d omega is preserved
assert zero((w**2 * n_tl) - (s * w)**2 * n0(s * w) * s)
planck_cold = 1 / (sp.exp(hb * w / (kB * T / s)) - 1)
assert zero(n_tl / planck_cold - s**3)
assert not zero((n_tl - planck_cold).subs(s, 2))       # control: not Planckian
assert zero((n_tl - planck_cold).subs(s, 1))

# added arrival-time stretching still misses reciprocity
F_slow = L / (4 * sp.pi * S**2 * s**2)
assert zero(DL(F_slow) / DA_tl - s) and not zero((s - s**2).subs(s, 2))
print('PASS F03')
