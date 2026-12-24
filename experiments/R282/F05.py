"""F05: comparison with the classes R272/F04 gave to the same 22 entries, and the range of counts."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from models import KEYS, VARIANTS, failing  # noqa: E402

text = (Path(__file__).resolve().parent.parent / "R272" / "F04.md").read_text()
assert "| MES; REV | each other, on a finite system |" in text

r272 = {"independent": "ACT BND PSN ALU CPS EQW GDC CND CRT PIN POS RVS",
        "dependent": "MES REV TRV GRP NOS", "unresolved": "NRM SVO OUT EGN LFE"}
here = {"needed": "RVS EGN PSN CRT CND OUT POS PIN CPS ALU EQW GDC",
        "redundant": "MES REV TRV SVO NOS GRP ACT BND LFE", "cannot fail": "NRM"}
for classes in (r272, here):
    flat = [k for v in classes.values() for k in v.split()]
    assert sorted(flat) == sorted(KEYS)
assert [len(v.split()) for v in r272.values()] == [12, 5, 5]
assert [len(v.split()) for v in here.values()] == [12, 9, 1]
assert {k for k in KEYS if any(failing(n) == {k} for n in VARIANTS)} == set(here["needed"].split())

# the chain of readings below 11 is argued in F05.md; only its arithmetic is repeated here
chain = ["RVS EGN ACT CRT CND OUT NOS CPS ALU EQW GDC".split()]
for gone in ("EGN", "EQW", "OUT"):
    chain.append([k for k in chain[-1] if k != gone])
assert [len(c) for c in chain] == [11, 10, 9, 8]
print("PASS F05 R272: 12/5/5; here: 12 needed, 9 redundant, 1 cannot fail")
