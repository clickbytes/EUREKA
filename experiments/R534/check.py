"""P187 controls. The registry is display data and is never executed."""
import json
from pathlib import Path
import subprocess
import sys

import sympy as s

root = Path(__file__).resolve().parents[2]
paper = json.loads((root / "papers/P187/registry.json").read_text())
assert paper["paper"] == "P187" and paper["revision"] == 1
assert list(paper["assumptions"]) == [f"A0{i}" for i in range(1, 7)]
assert [(r["id"], r["status"], r["check"]) for r in paper["equations"]] == [
    (f"F0{i}", status, "R534") for i, status in enumerate(
        ["CONDITIONAL", "DERIVED", "DERIVED", "COUNTEREXAMPLE", "CONDITIONAL"], 1)]
print("PASS P187 display IDs and statuses")

x, y, h, v, H = s.symbols("x y h v H", real=True)
a, b = -6, 24
u = -3*(x-2)**2/2 + 4
g = u.diff(x)
f1, f2 = s.Rational(-1, 7), s.Rational(2, 5)
def force(f, d):
    eta = 2*d*g*(h+f*g)
    return eta/(2*d)

P = s.simplify((force(f1, -3)-force(f2, 5))/(f1-f2))
assert s.expand(P-g**2) == s.expand(P-a*u-b) == 0
assert P.subs(x, 2) == 0 and u.subs(x, 2) == 4
print("PASS F01-F02 opposite test signs, negative slope and vertex")

z = s.Matrix([x-2, y+1])
direction = s.Matrix([3, -4])
Q = direction*direction.T/25
assert Q == Q.T == Q**2
U = s.Rational(a, 4)*(Q*z).dot(Q*z) - s.Rational(b, a)
assert s.expand(U.diff(x)**2 + U.diff(y)**2 - a*U-b) == 0
print("PASS F03 mixed rank-one projector")

nodes = [s.Rational(j, 2) for j in (-2, -1, 0, 1)]
weights = [-1, 3, -3, 1]
assert [sum(d*t**j for t,d in zip(nodes, weights)) for j in range(3)] == [0]*3
assert sum(d*max(t, 0)**2 for t,d in zip(nodes, weights))/sum(map(abs, weights)) == s.Rational(1,32)
print("PASS F04 third-difference normalization")

W = 7*x**3 - 2*x + 5
D = v*g
B = g.diff(x)*v**2 + g*(-3*H*v-W.diff(x)) + 3*H*D
inferred = -B/P+D**2*a/(2*P**2)
assert s.cancel(inferred-W.diff(x)/g) == 0
assert s.cancel(inferred).subs(x, 3) == s.Rational(-187, 3)
print("PASS F05 cubic potential, x != 2, negative signed control")

for child in (517, 525, 526, 527, 533):
    script = root / f"experiments/R{child}/check.py"
    subprocess.run([sys.executable, "-B", script], cwd=root,
                   stdout=subprocess.DEVNULL, check=True)
    print(f"PASS R{child} child")
