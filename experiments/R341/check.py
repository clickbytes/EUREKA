"""R341 F01: exact algebra of STO S1-S4 and a quotation check against the pinned source lines."""
import pathlib, re
import sympy as sp

here = pathlib.Path(__file__).resolve().parent
sto = here.parents[1] / "related" / "SPECIAL-THEORY-OF-OBJECTIVITY"

# Quotations: every "> [Qnn] `file:line` (ID): text" must be a substring of that line.
quotes = re.findall(r"^> \[Q(\d+)\] `([^:`]+):(\d+)` \(([^)]+)\): (.+)$", (here / "NOTES.md").read_text(), re.M)
assert len(quotes) == 48
for q, f, n, ident, text in quotes:
    assert text in (sto / f).read_text().split("\n")[int(n) - 1], (q, f, n)
need = {"O6", "E7", "S1", "S2", "S3", "S4"} | {f"N{i}" for i in range(1, 12)}
assert need <= {x[3] for x in quotes}

L, v, s = sp.symbols("Lambda v s", positive=True)
a = sp.symbols("a1:5", positive=True)
b = sp.symbols("b1:5", positive=True)
m = [a[i]*L + b[i]*v for i in range(4)]
f = [b[i]*v/m[i] for i in range(4)]
# S1
assert all(sp.simplify(mi.subs({L: s*L, v: s*v}, simultaneous=True) - s*mi) == 0 for mi in m)
# S2: exponents on (ln v, ln Lambda) are (f, 1-f)
row = [[v*sp.diff(sp.log(mi), v), L*sp.diff(sp.log(mi), L)] for mi in m]
assert all(sp.simplify(row[i][0] - f[i]) == 0 and sp.simplify(row[i][1] - (1 - f[i])) == 0 for i in range(4))
# S3: the difference of -d ln m between two kinds is -(f_A - f_B) d ln(v/Lambda)
x, y = sp.symbols("dx dy")
d = [f[i]*x + (1 - f[i])*y for i in range(4)]
assert sp.simplify((d[0] - d[1]) - (f[0] - f[1])*(x - y)) == 0
# S4: minor
L1, v1, L2, v2 = sp.symbols("L1 v1 L2 v2", positive=True)
R = sp.Matrix([[a[i]*L1 + b[i]*v1, a[i]*L2 + b[i]*v2] for i in range(2)])
assert sp.expand(R.det() - (a[0]*b[1] - a[1]*b[0])*(L1*v2 - L2*v1)) == 0
# one linear relation between two matter pairs
assert sp.simplify((f[2] - f[3])*(d[0] - d[1]) - (f[0] - f[1])*(d[2] - d[3])) == 0
# rank: matter ratios have one direction; with one independent direction (p, q) there are two
p, q = sp.symbols("p q")
g = sp.symbols("g1:5")
M = sp.Matrix([[g[0] - g[1], g[1] - g[0]], [g[2] - g[3], g[3] - g[2]]])
assert M.rank() == 1
T = sp.Matrix([[g[0] - g[1], g[1] - g[0]], [p, q], [1, 0]])
assert T.rank() == 2 and len(T.T.nullspace()) == 1   # three drifts, one relation
# negative control: a common change of v and Lambda is NOT invisible against a fixed Planck mass
assert sp.simplify((m[0]/sp.Symbol("M_Pl")).subs({L: s*L, v: s*v}, simultaneous=True) - m[0]/sp.Symbol("M_Pl")) != 0
assert sp.simplify(d[0].subs(y, x) - x) == 0 and d[0].subs(y, x) != 0
print("PASS R341")
