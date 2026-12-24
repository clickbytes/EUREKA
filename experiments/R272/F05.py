"""R272/F05: the ranked candidates name real ledger keys and cover six fields twice."""
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from subs import P, USED, CASES, KEPT

FIELDS = ["optics", "condensed matter", "statistical physics", "particle physics",
          "astrophysics", "cosmology", "fluid mechanics", "continuum mechanics"]


def main():
    text = (HERE / "F05.md").read_text()
    part = text.split("## Candidates for a next wave")[1].split("## Weakest step")[0]
    rows = [[c.strip() for c in line.split("|")[1:-1]] for line in part.splitlines() if line.startswith("| ")]
    fields = Counter(c for r in rows for c in r if c in FIELDS)
    groups = [("optics",), ("condensed matter",), ("statistical physics",), ("particle physics",),
              ("astrophysics", "cosmology"), ("fluid mechanics", "continuum mechanics")]
    for g in groups:
        assert sum(fields[f] for f in g) >= 2, g
    keys = set(re.findall(r"\b[A-Z][A-Z0-9]{2}\b", part)) - {"DOI"}
    keys = {k for k in keys if not re.fullmatch(r"FR\d", k)}
    assert keys <= set(P), keys - set(P)
    users = sorted(c for c, v in CASES.items() if v["verdicts"].get("FLX", ["REDUNDANT"])[0] != "REDUNDANT")
    assert users == ["FR08", "FR27", "FR34"] and "FLX" in KEPT
    assert len(KEPT) == 240 and keys <= USED | {"FLX"}
    print("PASS F05")


if __name__ == "__main__":
    main()
