"""Focused deterministic and policy checks for the pinned-source adapter."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

from analytical_sources import discover, scan  # noqa: E402


def must_raise(fn, label: str) -> None:
    try:
        fn()
    except ValueError:
        return
    raise AssertionError(f"expected ValueError: {label}")


def check_scan() -> list[dict]:
    records = scan()
    assert records == scan(), "scan output is not deterministic"
    json_text = json.dumps(records, sort_keys=True)
    assert json.loads(json_text) == records, "scan is not JSON serializable"
    required = {"lab", "pin", "path", "anchor", "id", "status"}
    assert all(required <= record.keys() for record in records)
    ids = {record["id"] for record in records}
    assert {
        "SEED.H", "TM.R", "STO.E", "SEED-G.CODATA", "MATTER.C1",
        "OBJECTIVITY.U", "MASS-CONFUSION.TICKS", "SIRA.DENSITY-MASS",
    } <= ids

    by_id = {record["id"]: record for record in records}
    for key, formula in (
        ("SEED.H", "f = √(1+z²)"),
        ("TM.R", "R_{ij}=b_i+a_iD_j"),
        ("STO.E", "dE = v dp + dU/γ"),
    ):
        item = by_id[key]
        assert item["status"] == "available", (key, item)
        assert formula in item["context"], (key, item["context"])
        assert isinstance(item.get("line"), int) and item["line"] > 0
        assert len(item["context"]) <= 1200

    # These are genuine source records, but neither establishes c from a new
    # analytical model: one indexes CODATA; the other explicitly uses c=1.
    seed_g = by_id["SEED-G.CODATA"]
    matter = by_id["MATTER.C1"]
    assert "CODATA" in seed_g["publication"]
    if matter["status"] == "available":
        assert "c = 1" in matter["context"]
    assert all(record["status"] in {"available","unavailable"} for record in records), records
    assert scan("SEED") == [by_id["SEED.H"]]
    must_raise(lambda: scan("invented-lab"), "unknown source lab")
    return records


def check_discovery() -> None:
    candidates = discover("SEED", limit=5)
    assert candidates == discover("SEED", limit=5), "discover output is not deterministic"
    assert 0 < len(candidates) <= 5, candidates
    assert all(item["status"] == "candidate_untrusted" for item in candidates)
    assert all(item["pin"] and item["line"] > 0 and item["path"] for item in candidates)
    assert all(len(item["context"]) <= 1200 for item in candidates)
    json.loads(json.dumps(candidates))
    must_raise(lambda: discover("SEED", 0), "nonpositive discovery limit")
    must_raise(lambda: discover("SEED", True), "boolean discovery limit")
    for lab in json.loads((ROOT/"docs/pins.json").read_text()):
        items = discover(lab,limit=1)
        assert all(item["status"] in {"candidate_untrusted","unavailable"} for item in items)


if __name__ == "__main__":
    rows = check_scan()
    check_discovery()
    counts = {}
    for row in rows:
        counts[row["status"]] = counts.get(row["status"], 0) + 1
    print(f"B05 sources: {len(rows)} exact anchors; statuses={counts}; bounded untrusted discovery PASS")
