"""Apply the accepted points of review.md to a patched STO tree. Usage: review_fixes.py local|global|open (run in the tree)."""
import sys
from pathlib import Path
v = sys.argv[1]
def rep(f, o, n):
    p = Path(f); t = p.read_text("utf-8"); assert t.count(o) == 1, (v, f, t.count(o), o[:60]); p.write_text(t.replace(o, n), "utf-8")
th = "docs/theory.md"
rep("docs/correspondence.md", "next, the ²²⁹Th nuclear clock, whose frequency moves with v/Λ_QCD about 10⁴ times faster than an atomic clock's (K_q = −1.19 × 10⁴, Fadeev, Berengut and Flambaum 2021) |", "next, the ²²⁹Th nuclear clock, expected to be much more sensitive to v/Λ_QCD than an atomic clock, by a factor not yet established (N6) |")
rep(th, "**Space must be closed (H1 to H6).**", "**With ΔΛ = 0, space must be closed (H1 to H6).**")
rep(th, "ends contracting and satisfies the closure can be", "ends contracting and satisfies the closure with ΔΛ = 0 can be")
rep(th, "Within this theory space must be closed.", "With ΔΛ = 0 space must be closed.")
rep("proofs/selfconsistency.py", "So within this theory (sequestering + dust), **space", "So with DeltaLambda = 0 (global sequestering + dust), **space")
rep("docs/decision-o5.md", "nothing cosmological; only O6 (N2, N5 to N11) can refute the theory", "nothing cosmological; the two-origin model behind O6 can fail if several clock drifts or free-fall differences do not fit one d ln(v/Λ_QCD) (theory.md, \"What would count against the two-origin model\")")
rep(th, "This is the refutable core: a bound", "This is the testable core: a bound")
rep("docs/bridges.md", "The theory's refutable core is", "The theory's testable core is")
rep("docs/theory-space.md", "meet in O6, the refutable core", "meet in O6, the testable core")
rep("docs/bridges.md", "O6 is the refutable part.", "O6 is the testable part.")
rep("README.md", "the falsifier table", "the table of bounds")
rep("docs/summary.md", "- In the global form only:", "- The two-origin model: detected clock drifts or free-fall differences that no single d ln(v/Λ_QCD) explains.\n- In the global form only:")
rep(th, "N6's expectation of a longer baseline stands.", "With the superseded K_q, a longer baseline is needed.")
rep("CONTRIBUTORS.md", "K_q = −1.19 × 10⁴ (arXiv:2112.13195, 2021, read).", "K_q = −1.19 × 10⁴ (arXiv:2112.13195, 2021, read). K_α since revised (arXiv:2407.17300); K_q not established, see N6.")
rep("tests/test_quadratic_field.py", "at most about 2e-6", "at most about 3e-6")
if v != "open":
    rep("docs/decision-o5.md", "Nothing is decided. If the global", "These data did not decide it. If the global")
if v == "local":
    rep("docs/theory-space.md", "| O5 closure Λ = κ⟨T⟩/4 |", "| O5 closure Λ = κ⟨T⟩/4 + ΔΛ (ΔΛ = 0 optional) |")
    rep("docs/theory-space.md", "O5 is a postulate, with its own refuter in cosmology.", "O5 is a postulate; its optional form ΔΛ = 0 has its own refuter in cosmology.")
    rep("docs/decision-o5.md", "O5 says that the vacuum", "O5 in its global form says that the vacuum")
    rep("tools/figures.py", "closure\\nΛ = κ⟨T⟩/4\"", "closure\\nΛ = κ⟨T⟩/4 + ΔΛ\"")
if v == "global":
    rep("docs/decision-o5.md", "Status: global form taken (see the top).", "Status: global form taken (see the top). The local form is not kept as a fallback.")
