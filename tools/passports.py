"""Research metadata and dependency projections. Display text always remains data."""
import json
from pathlib import Path

from atlas import unique_object

ROOT = Path(__file__).resolve().parents[1]
WEIGHTS = dict(I=25, T=20, C=20, N=15, R=10, F=10)
CODES = {
    "EQV": "equivalence", "DER": "derivation", "INV": "inverse reconstruction",
    "OBS": "identifiability obstruction", "BND": "sharp bound", "CNT": "counterexample",
    "ASM": "assumption", "ERR": "calculation error", "CON": "incompatible premises",
    "PRD": "conditional prediction", "EXP": "experimental support", "NOV": "novelty candidate",
}
STATUS_CODES = {"DERIVED": "DER", "EQUIVALENT": "EQV", "COUNTEREXAMPLE": "CNT"}


def score(values):
    if set(values) != set(WEIGHTS) or any(
        type(x) not in (int, float) or not 0 <= x <= 1 for x in values.values()
    ):
        raise ValueError("Expected six finite scores in [0,1] for I,T,C,N,R,F")
    return round(sum(values[k] * w for k, w in WEIGHTS.items()) / 100, 8)


def priorities(nodes, pins):
    data = json.loads((ROOT / "docs/research-priorities.json").read_text(),
                      object_pairs_hook=unique_object)
    for key, row in data.items():
        if "expression" not in nodes.get(key, {}):
            raise ValueError(f"Unknown priority ID {key}")
        for field in ("question", "rationale", "units", "lost", "recovered", "failure"):
            if not isinstance(row.get(field), str) or not row[field].strip():
                raise ValueError(f"Missing {key} {field}")
        if set(row["labs"]) - pins.keys() or set(row["codes"]) - CODES.keys():
            raise ValueError(f"Unknown source or code for {key}")
        row["priority"] = score(row["scores"])
    return data


def ranked(data):
    return sorted(data, key=lambda key: (-data[key]["priority"], key))


def ancestry(nodes, key):
    """Keep the entire reachable DAG, including alternate paths to a premise."""
    if "expression" not in nodes.get(key, {}):
        raise ValueError(f"Unknown formula {key}")
    seen = set()
    edges = []
    premises = {}
    todo = [key]
    while todo:
        current = todo.pop()
        if current in seen:
            continue
        seen.add(current)
        node = nodes[current]
        if "premise" in node:
            premises[current] = node["premise"]
        for parent in node.get("parents", []):
            edges.append((parent, current))
            todo.append(parent)
    return dict(premises=dict(sorted(premises.items())), edges=sorted(edges))


def passport(nodes, key, details):
    node = nodes[key]
    graph = ancestry(nodes, key)
    codes = set(details.get("codes", []))
    if node["status"] in STATUS_CODES:
        codes.add(STATUS_CODES[node["status"]])
    return dict(formula=key, record=node, graph=graph, context=details,
                classifications=sorted(codes), experimental_status="unassessed here",
                novelty="unassessed here")


def premise_diff(nodes, left, right):
    a = ancestry(nodes, left)["premises"]
    b = ancestry(nodes, right)["premises"]
    return {name: {key: nodes[key]["premise"] for key in sorted(keys)}
            for name, keys in [("common", a.keys() & b.keys()),
                               ("left_only", a.keys() - b.keys()),
                               ("right_only", b.keys() - a.keys())]}
