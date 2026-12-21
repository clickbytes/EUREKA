"""Run hand-translated symbolic controls with frozen input and premise provenance."""
import argparse
from pathlib import Path
import json
import re
import sys

import sympy as s

from batch import ROOT, catalog, closure, digest, encode, unique_object
from families import clock, energy, paths, rates

FAMILIES = {"energy": energy, "rates": rates, "phase": paths, "clock": clock}
OPERATIONS = frozenset("""invert differentiate integrate substitute break eliminate
    normalize expand limit dual dimensions bound remove propagate map""".split())
TEXT = {"key", "operation", "units", "domain", "fixed", "boundary", "claim", "limits"}
MANIFEST = ROOT / "tools/families/manifest.json"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)


def metadata(recipe):
    return {k: v for k, v in recipe.items() if k != "compute"}


def index(nodes, families=FAMILIES):
    recipes, primaries = {}, set()
    for family, module in families.items():
        for r in module.RECIPES:
            if set(r) != TEXT | {"inputs", "compute"} or not callable(r["compute"]):
                raise ValueError(f"{family} recipe schema")
            if any(not isinstance(r[k], str) or not r[k].strip() for k in TEXT):
                raise ValueError(f"{family} missing scope")
            key, ids, op = r["key"], r["inputs"], r["operation"]
            if not re.fullmatch(family + r"(?:\.[a-z][a-z0-9_]*)+", key) or key in recipes:
                raise ValueError(f"Bad or duplicate key {key}")
            if op not in OPERATIONS or not isinstance(ids, list) or not ids:
                raise ValueError(f"Missing operation or inputs for {key}")
            if any("expression" not in nodes.get(i, {}) for i in ids):
                raise ValueError(f"Unknown equation for {key}")
            if len(set(ids)) != len(ids) or ids[0] in primaries:
                raise ValueError(f"Duplicate input or primary for {key}")
            if op in {"substitute", "map"} and len(ids) < 2:
                raise ValueError(f"Second operand missing for {key}")
            recipes[key] = r
            primaries.add(ids[0])
    return recipes


def fingerprint(nodes, recipes, pins):
    return {key: digest(dict(recipe=metadata(r), pins=pins,
                             sources=closure(nodes, r["inputs"])))
            for key, r in recipes.items()}


def load():
    nodes = catalog()
    recipes = index(nodes)
    actual = fingerprint(nodes, recipes, read(ROOT / "docs/pins.json"))
    expected = read(MANIFEST)
    if actual != expected:
        changed = sorted(k for k in actual.keys() | expected.keys()
                         if actual.get(k) != expected.get(k))
        raise ValueError(f"Review stale inputs for {changed}")
    return recipes, actual


def select(recipes, keys, operation=None, inputs=None):
    if not keys or len(set(keys)) != len(keys) or any(k not in recipes for k in keys):
        raise ValueError("Select distinct, supported recipe keys")
    if len({k.split('.')[0] for k in keys}) != 1:
        raise ValueError("Disconnected families. Run each family separately.")
    chosen = [recipes[k] for k in keys]
    if operation and any(operation != r["operation"] for r in chosen):
        raise ValueError("Operation does not match registered recipe")
    if inputs is not None and (len(chosen) != 1 or inputs != chosen[0]["inputs"]):
        raise ValueError("Expected the exact ordered operands of one recipe")
    # Within one family require a connected graph of explicitly cited papers.
    remaining = [{ref.split('/')[0] for ref in r["inputs"]} for r in chosen]
    seen = remaining.pop()
    while remaining:
        for i, papers in enumerate(remaining):
            if seen & papers:
                seen.update(remaining.pop(i))
                break
        else:
            raise ValueError("Disconnected source papers")
    return chosen


def exact(value):
    if not isinstance(value, (s.Expr, s.Tuple)) or value.has(s.Float, s.oo, -s.oo, s.nan, s.zoo):
        raise ValueError("Expected exact finite symbolic output")
    if isinstance(value, s.Tuple):
        if not value:
            raise ValueError("Empty result")
        for item in value:
            exact(item)


def execute(recipe, sha):
    result, checks = recipe["compute"]()
    exact(result)
    if not isinstance(checks, dict) or not checks:
        raise ValueError("No residual provided")
    residuals = {}
    for name, value in checks.items():
        if not isinstance(name, str) or not name.strip() or not isinstance(value, s.Expr):
            raise ValueError("Expected named scalar residual")
        exact(value)
        reduced = s.simplify(value)
        if reduced != 0:
            raise ValueError(f"{recipe['key']} failed {name}: {reduced}")
        residuals[name] = str(reduced)
    return dict(metadata(recipe), source_sha256=sha, result=str(result),
                latex=s.latex(result), residuals=residuals)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list")
    commands.add_parser("all")
    group = commands.add_parser("family", help="Run the five linked controls")
    group.add_argument("name", choices=FAMILIES)
    run = commands.add_parser("run")
    run.add_argument("keys", nargs="+")
    run.add_argument("--operation", choices=sorted(OPERATIONS))
    run.add_argument("--inputs", nargs="+")
    args = parser.parse_args()
    recipes, hashes = load()
    if args.command == "list":
        for key, r in recipes.items():
            print(key, r["operation"], *r["inputs"])
        return
    if args.command == "family":
        chosen = select(recipes, [r["key"] for r in FAMILIES[args.name].RECIPES[:5]])
    elif args.command == "run":
        chosen = select(recipes, args.keys, args.operation, args.inputs)
    else:
        chosen = list(recipes.values())
    print(encode([execute(r, hashes[r["key"]]) for r in chosen]))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError) as error:
        sys.exit(str(error))
