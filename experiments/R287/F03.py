import sympy as sp

# F^2 vanishes for a null wave: F_ab = k_a e_b - k_b e_a with k.k = 0 and k.e = 0
g = sp.diag(-1, 1, 1, 1)
k = sp.Matrix([1, 0, 0, 1])
a1, a2, a3 = sp.symbols('a1 a2 a3')
e = a3 * k + sp.Matrix([0, a1, a2, 0])
F = (g * k) * (g * e).T - (g * e) * (g * k).T
F2 = sum((g * F * g)[i, j] * F[i, j] for i in range(4) for j in range(4))
assert sp.expand(F2) == 0
ebad = sp.Matrix([1, 0, 0, 0])
Fb = (g * k) * (g * ebad).T - (g * ebad) * (g * k).T
assert sum((g * Fb * g)[i, j] * Fb[i, j] for i in range(4) for j in range(4)) != 0

# Gordon metric: covector (-w, q, 0, 0) is null when |q| = n w, in the medium rest frame
n, w = sp.symbols('n w', positive=True)
u = sp.Matrix([1, 0, 0, 0])
h_inv = g.inv() + (1 - n**2) * u * u.T
p = sp.Matrix([-w, n * w, 0, 0])
assert sp.expand((p.T * h_inv * p)[0]) == 0
assert sp.expand((p.T * g.inv() * p)[0]) != 0

# translation of (3) from h to g
Ao, As, co, cs, ws, wo, ds, do = sp.symbols('A_o A_s c_o c_s w_s w_o d_s d_o', positive=True)
onez_h = (ws / (As * cs)) / (wo / (Ao * co))
sol = sp.solve(sp.Eq(Ao * ds, onez_h * As * do), ds)[0]
assert sp.simplify(sol - (ws / wo) * (co / cs) * do) == 0
# static dispersive medium: equal distances in n^2 dl^2
ns, no = sp.symbols('n_s n_o', positive=True)
sol = sp.solve(sp.Eq(no * ds, ns * do), ds)[0]
assert sp.simplify(sol - ns / no * do) == 0
assert sp.simplify(sol.subs({ns: 2, no: 1}) - do) != 0

# d(f b^2 k) = 0 is the same equation as d(b^2 k) = -b^2 k dln f
x = sp.symbols('x')
f, j = sp.Function('f')(x), sp.Function('j')(x)
assert sp.simplify(sp.diff(f * j, x) / f - (sp.diff(j, x) + j * sp.diff(sp.log(f), x))) == 0
print('PASS F03')
