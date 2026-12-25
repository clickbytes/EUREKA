import pathlib
s = pathlib.Path(__file__).resolve().parents[2].joinpath("correspondence/2026-12-25-question-zn-drift.md").read_text()
for t in ("1.9 × 10⁻¹⁶", "1 to 8 × 10⁻¹⁷", "4 × 10⁻⁹", "1.04 × 10⁻¹⁶"):
    assert t in s, t
assert "2.0 × 10⁻¹⁶" not in s
print("PASS R462")
