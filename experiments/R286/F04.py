"""R286/F04: ledger counts at the fixed commit, and the ADV clause (exact)."""
import json
import subprocess
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
raw = subprocess.run(["git", "-C", str(ROOT), "show", "1394edc:reconstruction/premises.json"],
                     capture_output=True, text=True, check=True).stdout
d = json.loads(raw)
use = {k: sorted(n for n, law in d["laws"].items() if k in law["verdicts"])
       for k in ("ADV", "INC", "GIL", "NWT", "ACT")}
assert use["ADV"] == ["FR41"] and use["INC"] == ["FR41"] and use["GIL"] == ["FR28"]
assert use["NWT"] == ["FR45"]
new = ("MVL", "ISP", "BAR", "PTF", "SMF", "RLB", "UNS", "ADB", "PFT")
assert not any(k in d["premises"] for k in new)
assert "NWT" in d["premises"] and len(d["premises"]) == 292 and len(d["laws"]) == 50
assert d["premises"]["ADV"]["text"] == "Velocity is carried by the flow itself, with coefficient one"

t, x, y, V, cc = sp.symbols("t x y V c")
# boost at a point: u'(x,t) = u(x+Vt,t) - V/k, so u'_t = u_t + V u_x and u'_x = u_x
U, Ut, Ux, k = sp.symbols("U Ut Ux k")
E = Ut + cc * U * Ux
residual = sp.expand((Ut + V * Ux) + cc * (U - V / k) * Ux - E)
assert sp.simplify(residual.subs(k, 1) - (1 - cc) * V * Ux) == 0  # velocity law: c = 1 only
assert sp.simplify(residual.subs(k, cc)) == 0                     # another law: any c
assert residual.subs({k: 1, cc: 2}) != 0

# chain rule: acceleration of a parcel with velocity v is v_t + v v_x
X = sp.Function("X")(t)
v = sp.Function("v")
acc = sp.diff(v(X, t), t).subs(sp.diff(X, t), v(X, t))
T = sp.Symbol("T")
expected = sp.diff(v(X, T), T).subs(T, t) + v(X, t) * sp.diff(v(x, t), x).subs(x, X)
assert sp.simplify((acc - expected).doit()) == 0

# c enters vorticity transport: with momentum u_t + c (u.grad)u = -grad h,
# omega_t = c curl(u x omega): vorticity of u is carried by c u
p, q = sp.Function("p")(t, x, y), sp.Function("q")(t, x, y)
om = sp.diff(q, x) - sp.diff(p, y)
ax = p * sp.diff(p, x) + q * sp.diff(p, y)
ay = p * sp.diff(q, x) + q * sp.diff(q, y)
curl_adv = sp.diff(ay, x) - sp.diff(ax, y)
assert sp.simplify(cc * curl_adv - (sp.diff(cc * p * om, x) + sp.diff(cc * q * om, y))) == 0
assert sp.simplify(curl_adv - (sp.diff(p * om, x) + sp.diff(q * om, y))) == 0

print("PASS F04")
