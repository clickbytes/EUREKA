"""Refresh the static coverage panel in the standalone STO atlas."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ATLAS = ROOT / "atlas/sto.html"
BASE = "https://github.com/clickbytes/EUREKA/blob/main/"
# One primary shelf per paper. Chapter subjects follow the HTML navigation.
SHELVES = {
    "Clock metrology": [17, 33, 43, 45, 61, 71, 82, 90, 94],
    "Relativistic mechanics": [1, 18, 19, 20, 21, 22, 34, 44, 66, 70, 72, 74, 75, 80, 81, 84, 85, 109, 110, 155],
    "Radiation and cavities": [49, 50, 51, 52, 86, 87, 97],
    "Photon transport": [53, 54, 55, 56, 57, 58, 59, 60, 62, 63, 64, 65, 73, 98],
    "Thermometry": [99, 100, 119, 127, 131, 132, 136, 139, 140, 144, 148, 151, 152, 159],
    "Clock models and inference": [67, 83, 92, 93, 96, 101, 102, 103, 104, 105, 111],
    "Gravity and compact stars": [23, 24, 25, 26, 27, 28, 29, 31, 32, 68, 116, 117, 118, 125, 126, 134, 135, 143, 154, 185, 186],
    "Fields and sources": [35, 36, 37, 38, 39, 40, 41, 42, 88, 95, 106, 107, 108, 112, 113, 114, 115, 121, 123, 124, 128, 129, 130, 133, 138, 141, 142, 147, 149, 150, 157, 158, 160, 163, 164, 165, 166, 167, 168, 169, 170, 172, 173, 174, 175, 176, 177, 179, 180, 181, 182, 183, 184, 190],
    "Matter and equations of state": [46, 47, 48, 137, 145, 153, 156],
    "Inverse problems and methods": [16, 30, 69, 89, 91, 120, 122, 146, 161, 162, 171, 178, 187, 188, 189],
}


def panel(html):
    papers = [f"P{i:03}" for shelf in SHELVES.values() for i in shelf]
    paths = {p.parent.name: p for p in ROOT.glob("papers/*/registry.json")}
    if sorted(papers) != sorted(paths):
        raise ValueError("Assign each registry once in SHELVES")
    reviews = {}
    for line in (ROOT / "FINDINGS/REVIEW.md").read_text().splitlines():
        if line.startswith("| E-"):
            _, evidence, status, sources, *_ = line.split("|")
            for run in re.findall(r"experiments/(R\d+)/RUN-001.md", sources):
                reviews[run] = (evidence.strip(), status.strip())

    subjects = {}
    nav = html.split("<nav", 1)[1].split("</nav>", 1)[0]
    for group in nav.split('<details class="domain"')[1:]:
        name = group.split("</small>", 1)[1].split("</summary>", 1)[0]
        if name not in SHELVES:
            raise ValueError(name)
        ids = re.findall(r'href="#([^"]+)"', group)
        ids = [key for key in ids if key != "sources"]
        runs = {key.split("-")[0] if key.startswith("R") else "R170" for key in ids}
        if len(runs) != group.count('name="chapters"'):
            raise ValueError(f"Check chapter IDs for {name}")
        for run in runs:
            for file in ("PLAN.md", "RUN-001.md", "check.py"):
                if not (ROOT / "experiments" / run / file).is_file():
                    raise ValueError(f"Missing {run}/{file}")
        subjects[name] = (len(ids), runs)
    if sum(count for count, _ in subjects.values()) != html.count("<section "):
        raise ValueError("Navigation and article disagree")

    total = linked = reviewed = chapters = 0
    rows = []
    atlas_runs = set().union(*(runs for _, runs in subjects.values()))
    for name, numbers in SHELVES.items():
        steps, runs = subjects.get(name, (0, set()))
        done = sum(reviews[r][1] in {"CONDITIONAL", "PROVEN", "REFUTED"} for r in runs)
        reviewed += done
        chapters += len(runs)
        links = []
        count = matches = 0
        for number in numbers:
            paper = f"P{number:03}"
            entries = json.loads(paths[paper].read_text())["equations"]
            count += len(entries)
            matches += sum(e["check"] in atlas_runs for e in entries)
            links.append(f'<a href="{BASE}papers/{paper}/registry.json">{paper}</a>')
        total += count
        linked += matches
        review = f"{done}/{len(runs)}" if runs else "—"
        pending = ", ".join(r for r in sorted(runs) if reviews[r][1] == "NEEDS_REVIEW")
        rows.append(f'<details><summary><span>{name}</span><span>{matches}/{count}</span>'
                    f'<span>{steps}</span><span>{review}</span></summary>'
                    f'<p>Registries · {" · ".join(links)}</p>'
                    f'<p>Pending chapter review · {pending or "—"}</p></details>')
    return f"""<details id="coverage">
<summary>Coverage · {total} registered formulas · {reviewed}/{chapters} chapters with a scoped review</summary>
<p>Each of the {len(papers)} papers has one primary subject. {linked}/{total} formula records cite a check run that also appears as an atlas chapter. Earlier chapters R170–R189 have standalone derivations, so a zero link count can coexist with published steps. Expand a subject for registries and pending reviews.</p>
<div class="coverage-head"><span>Subject</span><span>Run links</span><span>Steps</span><span>Review</span></div>
{chr(10).join(rows)}
<p>Steps follow the chapter subject. A review covers the specific claim in the <a href="{BASE}FINDINGS/REVIEW.md">review index</a>. A dash means no dedicated chapter. This inventory measures EUREKA’s documentation. <a href="{BASE}docs/STO-COVERAGE.md">Counting rules and research plan</a></p>
<h3>Five directions for new derivations</h3>
<ol>
<li>Shared events · How accurately must the gains be known to select the pair pattern? Start at <a href="#R214-F03">R214/F03</a>.</li>
<li>Photon transfer · Can two speeds separate phase models under correlated errors? See R168, R169 and <a href="#R188-F05">R188/F05</a>.</li>
<li>Clock spectroscopy · Can a third beat separate two candidate states? See R169 and <a href="#R171-F05">R171/F05</a>.</li>
<li>Gravity · Can two field readings separate source strength from interaction range? See P039 and P040.</li>
<li>Thermodynamics · How much can a causal material law constrain hidden energy exchange? See P097 and <a href="#R189-F01">R189/F01</a>.</li>
</ol>
</details>"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    html = ATLAS.read_text()
    before, rest = html.split("<!-- coverage:start -->")
    _, after = rest.split("<!-- coverage:end -->")
    updated = before + "<!-- coverage:start -->\n" + panel(html) + "\n<!-- coverage:end -->" + after
    if args.write:
        ATLAS.write_text(updated)
    elif html != updated:
        raise SystemExit("Stale coverage. Run python tools/atlas_coverage.py --write")
    print("PASS atlas coverage")
