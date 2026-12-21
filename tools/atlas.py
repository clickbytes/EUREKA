"""Validate display records as data and render the dependency graph."""
import json
import re
from graphlib import TopologicalSorter


def unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return result


def read_papers(root):
    papers = {}
    for folder in sorted((root / "papers").glob("P[0-9]*")):
        registry = (folder / "registry.json").read_text(encoding="utf-8")
        data = json.loads(registry, object_pairs_hook=unique_object)
        if data["paper"] != folder.name or not re.fullmatch(r"P\d{3}", folder.name):
            raise ValueError(folder)
        papers[folder.name] = data
    return papers


def render(papers):
    graph = {}
    sections = []
    for paper, data in papers.items():
        sections.extend([f"## [{paper}](../papers/{paper}/paper.pdf) · revision {data['revision']}", ""])
        for key, premise in data["assumptions"].items():
            if not re.fullmatch(r"A\d{2,}", key) or not premise:
                raise ValueError(key)
            graph[f"{paper}/{key}"] = []
            sections.append(f"- **{key}** {premise}")
        sections.extend(["", "| ID | Model | Status | Expression | Domain | Check |",
                         "|---|---|---|---|---|---|"])
        for item in data["equations"]:
            key = item["id"]
            node = f"{paper}/{key}"
            if node in graph or not re.fullmatch(r"[DF]\d{2,}", key):
                raise ValueError(node)
            fields = ["id", "model", "status", "expression", "domain", "check"]
            if not all(item.get(k) for k in fields) or not item["parents"]:
                raise ValueError(node)
            graph[node] = []
            for parent in item["parents"]:
                ref = parent if "/" in parent else f"{paper}/{parent}"
                if ref.startswith(paper + "/") and ref not in graph:
                    raise ValueError(f"Forward local parent {ref}")
                graph[node].append(ref)
            sections.append("| " + " | ".join(item[k].replace("|", "&#124;") for k in fields) + " |")
        sections.append("")
    for node, parents in graph.items():
        missing = set(parents)-graph.keys()
        if missing:
            raise ValueError(f"{node}: missing {missing}")
    TopologicalSorter(graph).prepare()
    edges = [f"    {parent} --> {node}".replace("/", "_")
             for node, parents in graph.items() for parent in parents]
    return "\n".join(["# EUREKA mathematical atlas", "", "```mermaid", "graph TD",
                      *edges, "```", "", *sections])


def verify(path, expected):
    if path.read_text(encoding="utf-8") != expected:
        raise ValueError("Stale atlas. Run python tools/check.py --write")

