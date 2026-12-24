"""R343 F01: the table quotes STO exactly, has at most 12 rows, and every row is complete."""
import ast
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
STO = HERE.parents[1] / "related" / "SPECIAL-THEORY-OF-OBJECTIVITY"
COMMIT = "27f8d868ed16cc121bd908dd641cb5859611d6a4"
KINDS = {"definition", "premise", "known theorem", "own proof", "limit", "test"}
FIELDS = ("Kind", "Premises", "Contradicted by", "Check at", "Proposed correction")


def show(path):
    return subprocess.run(["git", "-C", str(STO), "show", f"{COMMIT}:{path}"],
                          check=True, capture_output=True, text=True).stdout


theory = show("docs/theory.md").split("\n")


def matches(line, quote):
    return len(quote) > 20 and quote in theory[line - 1]


table = (HERE / "table.md").read_text()
rows = re.split(r"^## Row ", table, flags=re.M)[1:]
assert 0 < len(rows) <= 12
quotes = 0
for i, row in enumerate(rows, 1):
    assert row.startswith(f"{i} · ")
    for field in FIELDS:
        found = re.findall(rf"^- \*\*{field}:\*\* (.+)$", row, flags=re.M)
        assert len(found) == 1 and found[0].strip(), (i, field)
    assert re.search(r"^- \*\*Kind:\*\* (.+)$", row, flags=re.M)[1] in KINDS, i
    q = re.findall(r"^- \*\*Quote\*\* \(theory\.md:(\d+)\): (.+)$", row, flags=re.M)
    assert q, i
    for line, text in q:
        assert matches(int(line), text), (i, line, text)
        quotes += 1
    # every named proof function exists in the named file
    check = re.search(r"^- \*\*Check at:\*\* (.+)$", row, flags=re.M)[1]
    paths = re.findall(r"proofs/\w+\.py", check)
    if paths:
        defined = {n.name for p in paths for n in ast.parse(show(p)).body
                   if isinstance(n, ast.FunctionDef)}
        for name in re.findall(r"\b(?:[a-z]\d+[a-z]?_\w+|x_open_dust)\b", check):
            assert name in defined, (i, name)

# negative control: one changed digit, or the right words at the wrong line, must fail
good = "8.4 × 10⁻¹⁷ per year (clocks)"
assert matches(165, good)
assert not matches(165, good.replace("8.4", "1.04"))
assert not matches(164, good)

glossary = table.split("**Glossary**")[1].split("## Row")[0]
assert len(re.findall(r"^\d\. ", glossary, flags=re.M)) == 5
print(f"{len(rows)} rows, {quotes} quotations match {COMMIT[:8]}")
print("PASS R343")
