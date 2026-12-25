"""R422: the three single patches carry the decisions, differ only in the closure, and match recorded hashes."""
import hashlib, json, math
from pathlib import Path
H = Path(__file__).parent
rec = json.loads((H/"patches.json").read_text())
added = {}
for v in ("local", "global", "open"):
    raw = (H/f"all-{v}.patch").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == rec[v], v
    lines = raw.decode().split("\n")
    added[v] = "\n".join(l[1:] for l in lines if l.startswith("+") and not l.startswith("+++"))
    for text in ("1.04 × 10⁻¹⁶ per year", "at the end minus a²ȧ at the start", "need not hold where that equation is modified",
                 "This takes Λ = κ⟨T⟩/4, assuming that the bounce term", "sensitivity is not established (N6)",
                 "is not decided.", "arXiv:2012.12032", "What would count against the two-origin model",
                 "by a factor not yet established (N6)", "satisfies the closure with ΔΛ = 0", "testable core"):
        assert text in added[v], (v, text)
    assert "](end minus start)" not in added[v]
assert "optional hypothesis that can be left out" in added["local"]
assert "optional hypothesis" not in added["global"] and "taken by choice" in added["global"]
assert "status is still open" in added["open"]
# letter: crude number of copies. V ~ m_H^4 (eps^2/m_H^2)^N below dark energy, with A = eps^2/f, f = reduced Planck mass (eV)
A, f, mH, rho = 1e-11, 2.4e27, 1.25e11, (2.3e-3)**4
r = A*f/mH**2
N = math.log(rho/mH**4)/math.log(r)
assert 9 < N < 10
print("PASS R422")
