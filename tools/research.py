"""Inspect a formula, compare derivations, or select the next five questions."""
import argparse
import json
from itertools import combinations
import subprocess

from batch import ROOT, catalog
from passports import CODES, ancestry, passport, premise_diff, priorities, ranked

# Curated anchors. The cited upstream proposition keeps its original evidence status.
ANCHORS = {
    "P001/D01": ("SEED", "docs/dispersion-control.md", "f = √(1+z²)",
                 "Restrict to z ≥ 0. The norm, strict convexity and rest value select the root."),
    "P001/F03": ("SEED", "docs/dispersion-control.md", "f = 1 + ln cosh z",
                 "Multiply by U to obtain H. The trial law tests the implication of a speed cap."),
    "P022/F04": ("time-matters", "proofs/D1-068.md", "R_{ij}=b_i+a_iD_j",
                 "Integrate at constant shares with a_i=1-b_i and identify the integral of D with tau."),
    "P018/F03": ("SPECIAL-THEORY-OF-OBJECTIVITY", "docs/moving-calorimeter.md",
                 "(E + ΔE)² − (pc + cΔp)² = (U + Q)²",
                 "At fixed momentum rationalize the positive energy difference. At fixed velocity hold gamma constant."),
}


def upstream(key, pins):
    lab, path, anchor, mapping = ANCHORS[key]
    folder = ROOT / "related" / lab
    result = dict(formula=key, lab=lab, path=path, pin=pins[lab], anchor=anchor, mapping=mapping)
    if not (folder / ".git").exists():
        return dict(result, status="unavailable")
    text = subprocess.check_output(["git", "show", f"{pins[lab]}:{path}"], cwd=folder, text=True)
    if anchor not in text:
        raise ValueError(f"Upstream anchor changed for {key}")
    return dict(result, status="anchor found", line=text[:text.index(anchor)].count("\n") + 1)


def graph(nodes, key):
    lines = ["flowchart TD"]
    for parent, child in ancestry(nodes, key)["edges"]:
        lines.append(f"    {parent.replace('/', '_')} --> {child.replace('/', '_')}")
    return "\n".join(lines).rstrip()


def board(data):
    lines = ["# Five questions for review", "",
             "Generated from [research priorities](research-priorities.json). Scores schedule work. "
             "All ten proposals await a frozen research protocol. See [the method](RESEARCH.md).", "",
             "~~~mermaid", "flowchart TD"]
    for key in ranked(data)[:5]:
        lines.append(f'    {key.replace("/", "_")}["{key}"] --> review["Independent review"]')
    lines.extend(["    review --> next[Select next five]", "~~~", ""])
    for i, key in enumerate(ranked(data)):
        if i == 5:
            lines.extend(["## Reserve questions", ""])
        item = data[key]
        paper = key.split("/")[0]
        lines.extend([f"### [{key}](../papers/{paper}/registry.json) · {item['priority']:.3f}",
                      "", item["question"], "", item["rationale"], ""])
    return "\n".join(lines).rstrip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for name in ("show", "graph"):
        commands.add_parser(name).add_argument("formula")
    pair = commands.add_parser("compare")
    pair.add_argument("left")
    pair.add_argument("right")
    pair.add_argument("--normalize", action="store_true")
    pair.add_argument("--zero-share", action="store_true")
    commands.add_parser("rank")
    commands.add_parser("scan")
    commands.add_parser("upstream")
    commands.add_parser("board")
    index = commands.add_parser("index")
    index.add_argument("--code", choices=CODES)
    index.add_argument("--premise")
    args = parser.parse_args()
    nodes = catalog()
    pins = json.loads((ROOT / "docs/pins.json").read_text())
    data = priorities(nodes, pins)
    if args.action == "graph":
        print(graph(nodes, args.formula))
        return
    if args.action == "board":
        print(board(data))
        return
    if args.action == "rank":
        result = [dict(formula=k, **data[k]) for k in ranked(data)[:5]]
    elif args.action == "upstream":
        result = [upstream(k, pins) for k in ANCHORS]
    elif args.action == "scan":
        from normal_forms import SNAPSHOTS, compare
        result = [dict(ids=[a, b], premises=premise_diff(nodes, a, b),
                       algebra=compare(a, b, nodes, normalize=True))
                  for a, b in combinations(SNAPSHOTS, 2)]
    elif args.action == "compare":
        from normal_forms import compare
        left, right = args.left, args.right
        diff = premise_diff(nodes, left, right)
        result = dict(left=nodes[left], right=nodes[right], ids=[left, right],
                      premises=diff, algebra=compare(left, right, nodes, args.normalize, args.zero_share))
    elif args.action == "show":
        from normal_forms import describe
        key = args.formula
        if key not in nodes:
            raise ValueError(f"Unknown ID {key}")
        result = passport(nodes, key, data.get(key, {}))
        result["normal_form"] = describe(key, nodes[key]) or {"status": "unmapped"}
        result["pins"] = {lab: pins[lab] for lab in data.get(key, {}).get("labs", [])}
        if key in ANCHORS:
            result["upstream"] = upstream(key, pins)
    else:
        if args.premise and "premise" not in nodes.get(args.premise, {}):
            raise ValueError("Unknown premise ID")
        result = []
        for key, node in nodes.items():
            if "expression" not in node:
                continue
            card = passport(nodes, key, data.get(key, {}))
            if args.code and args.code not in card["classifications"]:
                continue
            if args.premise and args.premise not in card["graph"]["premises"]:
                continue
            result.append(card)
    print(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        raise SystemExit(str(error))
