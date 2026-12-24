"""F04: characteristic cone, Proca speeds, two-cone countermodel, k_F count."""
import itertools
import sympy as sp
from common import check, zero

K, Kl = sp.symbols("K K_light", positive=True)
om = sp.Symbol("omega", real=True)
kx, ky, kz = sp.symbols("kx ky kz", real=True)


def symbol(Kc, al=1, ga=0):
    gi = sp.diag(-Kc, 1, 1, 1)  # inverse metric
    k = sp.Matrix([-om, kx, ky, kz])
    ku = gi * k
    k2 = (k.T * ku)[0]
    # al (k^2 g^{nm} - k^n k^m) a_m + ga g^{nm} a_m = 0
    return al * (k2 * gi - ku * ku.T) + ga * gi, k2


M, k2 = symbol(K)
check(zero(k2 - (kx ** 2 + ky ** 2 + kz ** 2 - K * om ** 2)), "k^2")
on = {kx: 1, ky: 2, kz: 2, om: 3 / sp.sqrt(K)}
off = {kx: 1, ky: 2, kz: 2, om: 1 / sp.sqrt(K)}
check(M.subs(on).rank(simplify=True) == 1, "on cone: kernel 3 = 2 waves + gauge")
check(M.subs(off).rank(simplify=True) == 3, "off cone: pure gauge only")

mu, q = sp.symbols("mu q", positive=True)
w = sp.sqrt((q ** 2 + mu ** 2) / K)
gi = sp.diag(-K, 1, 1, 1)
k = sp.Matrix([-w, q, 0, 0])
ku = gi * k
# Proca: (k^2+mu^2) g a - k^n (k.a) = 0; transverse waves solve it.
P = ((k.T * ku)[0] + mu ** 2) * gi - ku * ku.T
a = sp.Matrix([0, 0, 1, 0])
check((P * a).applyfunc(sp.simplify) == sp.zeros(4, 1), "Proca transverse")
vg, vp = sp.diff(w, q), w / q
check(zero(vg * vp - 1 / K), "vg*vp=1/K")
check(sp.simplify(vg ** 2 - 1 / K).subs({q: 1, mu: 1, K: 1}) < 0, "group below cone")
check(sp.limit(vg, q, sp.oo) == 1 / sp.sqrt(K), "front")
check(sp.limit(vg, q, 0) == 0, "not frequency independent")

# Two cones. Linear coordinate maps act by congruence on both inverse metrics.
g1, g2 = sp.diag(-K, 1, 1, 1), sp.diag(-Kl, 1, 1, 1)
L = sp.Matrix([[2, 1, 0, 0], [1, 3, 0, 0], [0, 0, 1, 1], [0, 0, 0, 1]])
h1, h2 = L * g1 * L.T, L * g2 * L.T
lam = sp.Symbol("lam")
check(zero((h2 - lam * h1).det() - (L.det()) ** 2 * (g2 - lam * g1).det()), "pencil invariant")
check(set(sp.solve((g2 - lam * g1).det(), lam)) == {1, Kl / K}, "roots 1 and K'/K")

# Boosted light speed with the matter constant K.
v = sp.Symbol("v", real=True)
cl = 1 / sp.sqrt(Kl)
fwd = (cl - v) / (1 - K * cl * v)
back = (-cl - v) / (1 + K * cl * v)
aniso = sp.simplify(fwd + back)
check(aniso != 0 and sp.simplify(aniso.subs(Kl, K)) == 0, "anisotropy iff K'!=K")

# Gauge invariant k_F: Riemann-symmetric tensors minus epsilon and double trace.
pairs = list(itertools.combinations(range(4), 2))
sym = [(i, j) for i in range(6) for j in range(i, 6)]
check(len(sym) == 21, "pair-symmetric")
total_kF = len(sym) - 1 - 1
ricci_traceless = 4 * 5 // 2 - 1
check(total_kF == 19 and total_kF - ricci_traceless == 10, "19 = 9 + 10")
print("F04 ok")
