"""R280 independent review checks. Imports no author code. Register read only at the pinned commit."""
import copy
import json
import subprocess
import sys
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]

# 1. Frequency condition, by Taylor coefficients (not the author's second-derivative route).
y, r, c, bk, g1, g2, A, Bk = sp.symbols("y r c bk g1 g2 A Bk")
diff = g1*(c*y + bk)*(1+y)**r - g2*(A*y + Bk)
d2 = sp.diff(diff, y, 2).subs(y, 0)/2
d3 = sp.diff(diff, y, 3).subs(y, 0)/6
c_sol = sp.solve(d2, c)[0]
assert sp.factor(d3.subs(c, c_sol) + g1*bk*r*(r-1)*(r+1)/12) == 0       # so r=1 for r>0, bk>0
assert c_sol.subs(r, 1) == 0

# 2. No Planck law: the classical limit u -> nu^2 T already makes u unbounded (UBU is implied).
T, nu = sp.symbols("T nu", positive=True)
wien = nu**3*sp.exp(-nu/T)
assert sp.limit(wien, T, sp.oo) == nu**3                                 # the UBU countermodel breaks RJL
wsc_author = nu**2/(sp.exp(nu/T)-1)
assert sp.limit(wsc_author/(nu**2*T), T, sp.oo) == 1/nu                  # the WSC countermodel breaks RJL
repl = nu**4/(sp.exp(nu**2/T)-1)                                         # replacement: gap nu^2
assert sp.limit(repl/(nu**2*T), T, sp.oo) == 1                           # keeps RJL (and so UBU)
q = sp.exp(-nu**2/T)
assert sp.simplify(repl - q*(nu**4 + repl)) == 0                         # keeps RLU, CSB, RDB
f1, f2 = (repl/nu**3).subs({nu: 1, T: 1}), (repl/nu**3).subs({nu: 2, T: 2})
assert sp.N(f1 - f2, 30) != 0                                            # breaks WSC

# 3. A = 0 with upward dark jumps: impossible at low T for u >= 0, without using PLK or UBU.
u, c0, b0, B0, qq = sp.symbols("u c b B q", positive=True)
bal = c0 + b0*u - qq*B0*u
assert sp.simplify(bal.subs(qq, b0/(2*B0)) - (c0 + b0*u/2)) == 0         # positive bracket

# 4. No exact balance with Rayleigh-Jeans light: g1(c x + b al) e^x = g2(A x + B al).
x, al, a_, b_, c_, B_ = sp.symbols("x alpha A b c B")
e = (c_*x + b_*al)*sp.exp(x) - (a_*x + B_*al)
co = [sp.diff(e, x, n).subs(x, 0) for n in range(4)]
assert sp.solve(co, [a_, b_, c_, B_], dict=True) == [{a_: 0, b_: 0, c_: 0, B_: 0}]

# 5. Ladder. Wigner recursion from E = (lam w/2){a,a^+}, E_n = lam w (n+h0), x0 = 0.
h = sp.symbols("h0", positive=True)
xs = [sp.Integer(0)]
for n in range(8):
    xs.append(sp.expand(2*(n+h) - xs[n]))
assert [sp.expand(xs[n+1]-xs[n]) for n in range(6)] == [2*h, 2-2*h]*3
assert sp.solve([xs[2]-2*xs[1]], h) in ([sp.Rational(1, 2)], {h: sp.Rational(1, 2)})
# Without that quadratic form, a^+a = N holds with ANY offset in E = lam w (N+h0).
M = 7
a = sp.zeros(M)
for n in range(1, M):
    a[n-1, n] = sp.sqrt(n)
N = sp.diag(*range(M))
E = N + h*sp.eye(M)
assert a.T*a == N and (E*a - a*E + a).expand() == sp.zeros(M)             # ABL, STP: h0 free
assert (a*a.T - a.T*a)[:M-1, :M-1] == sp.eye(M-1)
# Highest step: the vacuum still emits, so a cut ladder does not remove spontaneous emission.
assert (a*a.T)[0, 0] == 1 and (a*a.T)[M-1, M-1] == 0
# STP broken by a = U sqrt(N): absorption exists, the vacuum emits nothing.
U = sp.Matrix([[1, 0, 0], [0, 0, 1], [0, 1, 0]])
s = U*sp.diag(0, 1, sp.sqrt(2))
assert (s.T*s)[1, 1] == 1 and (s*s.T)[0, 0] == 0

# 6. The author's LCP countermodel is not a unitary evolution.
sp_ = sp.Matrix([[0, 0], [1, 0]])
a2 = sp.Matrix([[0, 1], [0, 0]])
V = sp.kronecker_product(sp_, a2) + sp.kronecker_product(sp_.T, sp.sqrt(2)*a2.T)
assert V != V.H

# 7. Thermal balance for any step content and matrix elements.
z = sp.symbols("z", positive=True)
g = [2, 1, 3]
F = [sp.Matrix(g[n], g[n+1], lambda i, j: 2 + i - j + n) for n in range(2)]
up = sum(z**(n+1)*(F[n].T*F[n]).trace() for n in range(2))
down = sum(z**n*(F[n]*F[n].T).trace() for n in range(2))
assert sp.expand(z*down - up) == 0

# 8. A line of finite width breaks exact balance with Planck light (two-frequency line, gap 2).
ui = [k**3*z**k/(1-z**k) for k in (1, 3)]
upr = sum(ui)
dnr = sum(v + k**3 for v, k in zip(ui, (1, 3)))
assert sp.cancel(upr - z**2*dnr) != 0

# 9. Price, from the register at the pinned commit.
data = json.loads(subprocess.check_output(["git", "-C", str(ROOT), "show", "1394edc:reconstruction/premises.json"]))


def base(d, case):
    out = set()
    for key, (verdict, _) in d["laws"][case]["verdicts"].items():
        if verdict != "REDUNDANT":
            src = d["premises"][key].get("from")
            out |= base(d, src) if src else {key}
    return out


def total(d):
    return set().union(*(base(d, case) for case in d["laws"]))


old = total(data)
assert len(old) == 275
assert {"CSB", "EGN", "AEQ", "DIM", "LCA", "VEC"} <= old
assert not {"LCP", "GLD", "LOW", "NTP", "ABL", "RDB", "JQM", "ISL"} & set(data["premises"])
assert "VEC" not in data["laws"]["FR20"]["verdicts"]
new = copy.deepcopy(data)
v = new["laws"]["FR20"]["verdicts"]
for k in ("CWT", "OSP", "EJO"):
    del v[k]
for k in ("LCP", "GLD", "LOW", "NTP", "ABL", "RDB", "CSB", "EGN", "AEQ"):
    new["premises"].setdefault(k, {"origin": "new", "class": "law", "text": k})
    v[k] = ["NEEDED", "-"]
assert len(total(new)) == 278
assert len(total(new) | {"JQM", "ISL"}) == 280
# Second round.
# 10. The new LCP countermodel, with its coupling a1+a2 as written, breaks ABL.
K = 3
low = sp.Matrix(K, K, lambda i, j: sp.sqrt(j) if j == i+1 else 0)
m1, m2 = sp.kronecker_product(low, sp.eye(K)), sp.kronecker_product(sp.eye(K), low)
C = m1 + m2
dark = sp.zeros(K*K, 1)
dark[1*K+0], dark[0*K+1] = 1/sp.sqrt(2), -1/sp.sqrt(2)                  # one step, N = 1
bright = sp.Matrix([abs(v) for v in dark])
assert (C*dark).norm() == 0 and sp.simplify((C*bright).norm()**2) == 2   # same N, rates 0 and 2
# A repair: the two operators lead to different upper sublevels, so their rates add.
up2 = [sp.Matrix([0, 1, 0]), sp.Matrix([0, 0, 1])]                      # lower state, two upper
g = sp.Matrix([1, 0, 0])
W = sp.kronecker_product(up2[0]*g.T, m1) + sp.kronecker_product(up2[1]*g.T, m2)
block = (W.H*W)[:K*K, :K*K]
assert block == m1.T*m1 + m2.T*m2                                        # = N: ABL holds
assert all(block[i*K+j, i*K+j] == i+j for i in range(K) for j in range(K))
# 11. Temperature-dependent gap countermodel and the replacement Wien-scaling model.
kap, n = sp.symbols("kappa n", positive=True)
assert sp.cancel(kap*n - (n/(n+1))/2*(2*kap + 2*kap*n)) == 0
# 12. If one constant for atom and light is its own row, the upper count is not 281.
assert len(total(new) | {"JQM", "ISL", "SHL", "LAM"}) == 282
print("PASS R280 independent review")
