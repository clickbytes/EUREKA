"""Offline symbolic regression and provenance checks. Never evaluate registry strings."""
import json
import subprocess
import sys
from pathlib import Path
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "papers/P001"
data = json.loads((P / "registry.json").read_text())
nodes = set(data["assumptions"])
edges = []
for item in data["equations"]:
    key = item["id"]
    if key in nodes or not item["parents"] or set(item["parents"]) - nodes:
        raise ValueError(f"{key}: duplicate, forward or missing parent")
    nodes.add(key)
    edges.extend((parent, key) for parent in item["parents"])
    if not all(item.get(k) for k in ("domain", "model", "status", "expression", "check")):
        raise ValueError(key)

z, p = s.symbols("z p", real=True)
a, U, m, c = s.symbols("a U m c", positive=True)
r = s.sqrt(1+z**2)
f = 1+s.log(s.cosh(a*z))/a
l = f.subs(a, 1)
H = U*f.subs(z, p*c/U)
fixed = H.subs(U, a*m*c**2)
def norm(h):
    return s.diff(h,z)**2 + (h-z*s.diff(h,z))**2

tests = {
    "newton": [s.diff(U+p**2/(2*m),p)-p/m],
    "root": [r**2-z**2-1, s.diff(r,z)-z/r, s.limit(s.diff(r,z),z,s.oo)-1],
    "norm": [norm(r)-1, (1+z**2)*s.diff(r,z)-z*r],
    "offset": [s.diff(f,z,2).subs(z,0)-a, s.diff(fixed,a)-m*c**2,
               s.diff(fixed,p)-c*s.tanh(p/(m*c))],
    "log": [s.diff(l,z)-s.tanh(z), s.limit(s.diff(l,z),z,s.oo)-1],
    "series": [s.series(r,z,0,8).removeO()-(1+z**2/2-z**4/8+z**6/16),
               s.series(l,z,0,8).removeO()-(1+z**2/2-z**4/12+z**6/45),
               s.series(l-r,z,0,8).removeO()-z**4/24+29*z**6/720]
}
if set(tests) != {i["check"] for i in data["equations"]}:
    raise ValueError("Check coverage mismatch")
for name, residuals in tests.items():
    for value in residuals:
        if s.simplify(value) != 0:
            raise ValueError((name,value))
    print("PASS",name)
if not 1.0869 < float(norm(l).subs(z,2)) < 1.0870:
    raise ValueError("Negative control unexpectedly passed the norm")
print("z=2: R, L, L norm",*[float(x.subs(z,2)) for x in (r,l,norm(l))])
graph = "graph TD\n" + "".join(f"    {u} --> {v}\n" for u,v in edges)
atlas = "# EUREKA mathematical atlas\n\n[P001](../papers/P001/paper.pdf) · working revision 1\n\n"
atlas += "```mermaid\n"+graph+"```\n\n"
atlas += "\n".join(f"- **{k}** {v}" for k,v in data["assumptions"].items())
atlas += "\n\n| ID | Model | Status | Expression | Domain |\n|---|---|---|---|---|\n"
for i in data["equations"]:
    atlas += "| {id} | {model} | {status} | `{expression}` | `{domain}` |\n".format(**i)
path = ROOT / "atlas/README.md"
if "--write" in sys.argv:
    path.write_text(atlas,encoding="utf-8")
if path.read_text(encoding="utf-8") != atlas:
    raise ValueError("Stale atlas. Run python tools/check.py --write")
if "--pins" in sys.argv:
    for name,sha in json.loads((ROOT/"docs/pins.json").read_text()).items():
        row = subprocess.check_output(["git","ls-tree","HEAD","related/"+name],cwd=ROOT,text=True)
        if not row.startswith("160000 commit "+sha+"\t"):
            raise ValueError("Pin mismatch: "+name)
    print("PASS gitlinks")
