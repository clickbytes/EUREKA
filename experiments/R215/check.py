"""E-154 adjudication. Exact symbolic and rational witnesses only."""
from pathlib import Path
import subprocess
import sys
import sympy as sp

HERE = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Enable assertions")
for source in ("s4_windows.py", "review.py"):
    subprocess.run([sys.executable, HERE / source], check=True)

# F03. Reverse orientation as well as right-hand side. Cross multiplication
# alone would lose the sign of the recovered action.
for rows in (sp.Matrix([[1, 1], [1, 2]]), sp.Matrix([[1, 2], [1, 1]])):
    for p, q in [(1, 3), (0, 1), (1, 0), (3, -1), (-1, 2)]:
        y = rows * sp.Matrix([p, q])
        a, b, d, e = list(rows)
        D = a*e-b*d
        P, Q = (e*y[0]-b*y[1])/D, (a*y[1]-d*y[0])/D
        assert (P, Q) == (p, q)
        assert bool(P > 0 and Q > 0) == (p > 0 and q > 0)

# Duplicate windows with common composition rows must be proportional.
Y = sp.Matrix([[1, 1], [1, 2]])
assert Y.rank() == 2  # independent action columns, impossible duplicates
t = sp.symbols("t", positive=True)
v = sp.Matrix([1, t]) / (1 + t)
assert (sp.Matrix([[1, 1], [3, 3]]) * v).applyfunc(sp.cancel) == sp.Matrix([1, 3])

# F04. A fixed positive mixed row must be a positive combination after
# accounting for any separable gains. This target violates that cone.
assert Y.T.inv() * sp.Matrix([2, 5]) == sp.Matrix([-1, 3])
assert Y.T.inv() * sp.Matrix([2, 3]) == sp.Matrix([1, 1])

# F05. Curved response at three different positive ratios.
x, y, z = sp.symbols("x y z", positive=True)
V = sp.Matrix([[1, 1, 1], [x, y, z], [x*x, y*y, z*z]])
assert sp.expand(V.det() - (y-x)*(z-x)*(z-y)) == 0
assert V.subs({x: 1, y: 2, z: 3}).det() == 2
assert V.subs(z, y).det() == 0
print("PASS calibrated inverse orientation, strict edges, duplicates, cone, nonlinear rank")
