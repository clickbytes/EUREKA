"""Read reviewed analytical anchors from the repository's pinned gitlinks.

No source registry, prose, or discovered line is executed or parsed as algebra.
Candidate discovery is deliberately labelled untrusted.
"""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
MAPPING_PATH = ROOT / "integrations" / "mappings" / "sources.json"
REQUIRED_KEYS = ("lab", "pin", "path", "anchor", "id", "status")


def _run(args: list[str], *, cwd: Path = ROOT) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        args,
        cwd=cwd,
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=10,
    )


def _mapping() -> dict[str, Any]:
    value = json.loads(MAPPING_PATH.read_text(encoding="utf-8"))
    if (value.get("version") != 1 or not isinstance(value.get("sources"), list)
            or not isinstance(value.get("gitlinks"), dict)):
        raise ValueError("unsupported analytical source mapping")
    for lab, gitlink in value["gitlinks"].items():
        rel = Path(gitlink)
        if not isinstance(lab, str) or rel.is_absolute() or ".." in rel.parts:
            raise ValueError("invalid pinned gitlink mapping")
    seen: set[str] = set()
    for source in value["sources"]:
        required = {"lab", "gitlink", "id", "path", "anchor", "needle", "publication"}
        if not required <= source.keys():
            raise ValueError("incomplete source mapping record")
        rel = Path(source["path"])
        gitlink = Path(source["gitlink"])
        if rel.is_absolute() or ".." in rel.parts or gitlink.is_absolute() or ".." in gitlink.parts:
            raise ValueError("source mappings must stay within a pinned gitlink")
        if value["gitlinks"].get(source["lab"]) != source["gitlink"]:
            raise ValueError("source anchor gitlink does not match lab mapping")
        identity = source["id"]
        if identity in seen:
            raise ValueError(f"duplicate source id: {identity}")
        seen.add(identity)
    return value


def _pins() -> dict[str, str]:
    result = _run(["git", "show", "HEAD:docs/pins.json"])
    if result.returncode:
        raise RuntimeError("could not read committed docs/pins.json")
    value = json.loads(result.stdout)
    if not isinstance(value, dict):
        raise ValueError("committed docs/pins.json is not an object")
    return value


def _state(source: dict[str, Any], pins: dict[str, str]) -> tuple[str | None, str | None]:
    """Return (pin, reason); reason is None only for a usable pinned tree."""
    lab, link = source["lab"], source["gitlink"]
    pin = pins.get(lab)
    if not isinstance(pin, str) or not re.fullmatch(r"[0-9a-f]{40}", pin):
        return pin if isinstance(pin, str) else None, "no valid committed pin for lab"

    tree = _run(["git", "ls-tree", "HEAD", "--", link])
    if tree.returncode:
        return pin, "could not inspect committed gitlink"
    entry = tree.stdout.strip()
    if not entry:
        return pin, "committed gitlink is absent"
    metadata, path = entry.split("\t", 1)
    fields = metadata.split()
    if path != link or len(fields) != 3 or fields[0] != "160000":
        return pin, "committed path is not a gitlink"
    if fields[2] != pin:
        return pin, "committed gitlink does not match docs/pins.json"

    repo = ROOT / link
    if not (repo/".git").exists():
        return pin, "submodule is not initialized"
    head = _run(["git", "-C", str(repo), "rev-parse", "HEAD"])
    if head.returncode:
        return pin, "submodule is not initialized"
    if head.stdout.strip() != pin:
        return pin, "initialized submodule HEAD does not match the committed pin"
    return pin, None


def _record(source: dict[str, Any], pins: dict[str, str]) -> dict[str, Any]:
    pin, reason = _state(source, pins)
    result: dict[str, Any] = {
        "lab": source["lab"],
        "pin": pin,
        "path": source["path"],
        "anchor": source["anchor"],
        "id": source["id"],
        "status": "unavailable" if reason else "available",
        "publication": source["publication"],
    }
    if reason:
        result["context"] = reason
        return result

    show = _run(["git", "-C", str(ROOT / source["gitlink"]), "show", f"{pin}:{source['path']}"])
    if show.returncode:
        result["status"] = "unavailable"
        result["context"] = "pinned source file is unavailable"
        return result
    lines = show.stdout.splitlines()
    needle = source["needle"]
    index = next((i for i, line in enumerate(lines) if needle in line), None)
    if index is None:
        result["status"] = "anchor_missing"
        result["context"] = "configured anchor text is absent at the pinned revision"
        return result
    result["line"] = index + 1
    context = lines[max(0, index - 1): min(len(lines), index + 3)]
    result["context"] = "\n".join(context)[:1200]
    return result


def scan(lab: str | None = None) -> list[dict[str, Any]]:
    """Return reviewed anchors from exact committed pins as JSON-safe records."""
    mapping = _mapping()
    sources = mapping["sources"]
    if lab is not None:
        sources = [source for source in sources if source["lab"] == lab]
        if not sources:
            raise ValueError(f"unknown analytical source lab: {lab}")
    pins = _pins()
    result = [_record(source, pins) for source in sources]
    if any(not all(key in record for key in REQUIRED_KEYS) for record in result):
        raise AssertionError("internal source record is incomplete")
    return result


def discover(lab: str, limit: int = 20) -> list[dict[str, Any]]:
    """Find bounded candidate formula lines in one exact pinned gitlink.

    Returned line text is untrusted prose and needs review. This function only
    calls `git grep` on the pinned tree; it never executes source content.
    """
    if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 100:
        raise ValueError("limit must be an integer from 1 through 100")
    mapping = _mapping()
    group = [source for source in mapping["sources"] if source["lab"] == lab]
    if lab not in mapping["gitlinks"]:
        raise ValueError(f"unknown analytical source lab: {lab}")
    source = group[0] if group else {
        "lab": lab,
        "gitlink": mapping["gitlinks"][lab],
        "path": ".",
        "id": "DISCOVERY",
        "anchor": "unreviewed candidate formula line",
    }
    pins = _pins()
    pin, reason = _state(source, pins)
    if reason:
        return [{
            "lab": lab, "pin": pin, "path": source["path"], "anchor": "formula-line candidate",
            "id": "DISCOVERY", "status": "unavailable", "context": reason,
        }]

    policy = mapping["discover"]
    pattern = policy["pattern"]
    if not isinstance(pattern, str):
        raise ValueError("invalid discovery pattern")
    process = subprocess.Popen(
        [
            "git", "-C", str(ROOT / source["gitlink"]), "grep", "-n", "-I", "-E",
            pattern, pin, "--", *policy["extensions"],
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    candidates: list[dict[str, Any]] = []
    assert process.stdout is not None
    try:
        while len(candidates) < limit:
            raw = process.stdout.readline(4096)
            if not raw:
                break
            truncated = len(raw) >= 4096 and not raw.endswith("\n")
            if truncated:
                # Discard the remainder of an unusually long matched source line.
                while True:
                    tail = process.stdout.readline(4096)
                    if not tail or tail.endswith("\n"):
                        break
            parts = raw.rstrip("\r\n").split(":", 3)
            if len(parts) == 4 and parts[0] == pin:
                _, path, line_text, text = parts
            elif len(parts) == 3:
                path, line_text, text = parts
            else:
                continue
            if not line_text.isdigit():
                continue
            candidates.append({
                "lab": lab,
                "pin": pin,
                "path": path,
                "anchor": "unreviewed candidate formula line",
                "id": f"candidate:{path}:{line_text}",
                "status": "candidate_untrusted",
                "line": int(line_text),
                "context": text[:min(1200, policy["maximum_context_chars"])],
            })
        if len(candidates) == limit and process.poll() is None:
            process.terminate()
    finally:
        if process.poll() is None:
            process.terminate()
        process.wait(timeout=2)
        process.stdout.close()
    return candidates
