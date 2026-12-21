import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "tools"))
from atlas import read_papers, render, verify

def rejected(call):
    try:
        call()
    except ValueError as error:
        print("PASS rejected", error)
        return
    raise AssertionError("accepted invalid fixture")

papers = read_papers(root)
verify(root / "atlas/README.md", render(papers))
rows = papers["P016"]["equations"]
rows.append(rows[0])
rejected(lambda: render(papers))
rows.pop()
rows[0]["parents"].append("P999/F01")
rejected(lambda: render(papers))
rows[0]["parents"][-1] = "P017/F02"
rejected(lambda: render(papers))
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "atlas.md"
    path.write_text("obsolete")
    rejected(lambda: verify(path, render(read_papers(root))))
