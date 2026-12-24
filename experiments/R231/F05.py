"""R231/F05: each law and symmetry has one experiment row; each domain entry has one failure row."""
import importlib.util
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent

def main():
    spec = importlib.util.spec_from_file_location("r231_f01", HERE / "F01.py")
    f01 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(f01)
    want = sorted(f01.CLASS["LAW"] + f01.CLASS["SYMMETRY"])
    text = (HERE / "F05.md").read_text()
    laws = text.split("## One experiment per law or symmetry")[1].split("## Where premises fail")[0]
    rows = sorted(re.findall(r"^\| ([A-Z]{3}) \|", laws, re.M))
    assert rows == want, set(want) ^ set(rows)
    assert rows != sorted(want + ["ONE"])  # control: a derived entry has no row
    domain = text.split("## Domain entries")[1].split("## Limits")[0]
    listed = [k for row in re.findall(r"^\| ([A-Z]{3}(?:, [A-Z]{3})*) \|", domain, re.M) for k in row.split(", ")]
    assert sorted(listed) == sorted(f01.CLASS["DOMAIN"])
    print("PASS F05")

if __name__ == "__main__":
    main()
