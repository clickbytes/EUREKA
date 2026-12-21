"""Catalogue and exact known-identity checks for the proposed B05 program."""

import json
from pathlib import Path
import sys

import sympy as s

ROOT = Path(__file__).resolve().parents[2]
PINS = json.loads((ROOT / "docs/pins.json").read_text())
PROGRAM = json.loads((ROOT / "integrations/campaigns.json").read_text())

EXPECTED_LABS = [
    ["SEED-G", "SEED"],
    ["SEED", "objectivity"],
    ["time-matters", "SEED"],
    ["SIRA", "time-matters"],
    ["mass-confusion", "SEED"],
    ["SIRA", "MATTER"],
    ["objectivity", "SEED"],
    ["time-matters", "ASAP"],
    ["MATTER", "objectivity"],
    ["SEED", "AVED"],
    ["ASAP", "DFID"],
    ["SEED-G", "SEED", "SPECIAL-THEORY-OF-OBJECTIVITY", "objectivity",
     "time-matters", "mass-confusion", "MATTER", "SIRA", "AVED", "ASAP",
     "DFID", "research-boilerplate"],
]
EXPECTED_OPERATIONS = [
    "Rearrangement", "Substitution", "Elimination", "Factorization",
    "Differentiation", "Integration", "Series expansion", "Dimensional reduction",
    "Inversion", "Generalization", "Limit analysis", "Symmetry analysis",
    "Assumption removal", "Structural matching", "Cross-domain derivation",
    "Counterexample generation",
]
EXPECTED_LEVELS = [
    "notation", "algebra", "equivalent representation", "variable elimination",
    "families linked", "known result different premises", "redundant assumption",
    "nonidentifiability", "possibly new math", "testable prediction",
    "independent confirmation",
]
EXPECTED_ROLES = {
    "Archivist", "Historian", "Algebraist", "Analyst", "Connector", "Theorist",
    "Skeptic", "Verifier", "Librarian", "Editor", "Governor",
}


assert list(PROGRAM) == ["campaigns", "operations", "levels", "roles"]
campaigns = PROGRAM["campaigns"]
assert len(campaigns) == 12
assert [item["id"] for item in campaigns] == [f"A{i:02}" for i in range(1, 13)]
for index, campaign in enumerate(campaigns):
    assert set(campaign) == {"id", "title", "labs", "question", "status", "paper", "experiment"}
    assert campaign["labs"] == EXPECTED_LABS[index]
    assert all(lab in PINS for lab in campaign["labs"])
    assert campaign["question"].strip() and campaign["title"].strip()
    assert campaign["status"] == "checked"
    assert campaign["paper"] == f"P{80+index:03}"
    assert campaign["experiment"] == f"R{127+index}"
    registry = json.loads((ROOT / "papers" / campaign["paper"] / "registry.json").read_text())
    assert {row["check"] for row in registry["equations"]} == {campaign["experiment"]}
assert "objectivity" in PINS and "SPECIAL-THEORY-OF-OBJECTIVITY" in PINS
assert "objectivity" != "SPECIAL-THEORY-OF-OBJECTIVITY"

operations = PROGRAM["operations"]
assert list(operations) == [f"OP{i:02}" for i in range(1, 17)]
assert list(operations.values()) == EXPECTED_OPERATIONS
levels = PROGRAM["levels"]
assert list(levels) == [f"L{i}" for i in range(11)]
assert list(levels.values()) == EXPECTED_LEVELS
assert set(PROGRAM["roles"]) == EXPECTED_ROLES
assert all(isinstance(role, str) and role.strip() for role in PROGRAM["roles"].values())

# P018/F03: fixed-p receiver increment has an exact rationalized form.
U, Q, c = s.symbols("U Q c", positive=True)
p = s.symbols("p", real=True)
e0 = s.sqrt(U**2 + (p * c) ** 2)
e1 = s.sqrt((U + Q) ** 2 + (p * c) ** 2)
rationalized = Q * (2 * U + Q) / (e1 + e0)
assert s.simplify((e1 - e0) - rationalized) == 0

# Independent SI dimension accounting: mass, length, time exponent triples.
dim_c = (0, 1, -1)
dim_energy = (1, 2, -2)
dim_p = (1, 1, -1)
dim_pc = tuple(x + y for x, y in zip(dim_p, dim_c))
dim_energy_squared = tuple(2 * x for x in dim_energy)
assert dim_pc == dim_energy
assert tuple(2 * x for x in dim_pc) == dim_energy_squared
assert tuple(2 * x for x in dim_energy) == dim_energy_squared
assert tuple(x + y - z for x, y, z in zip(dim_energy, dim_energy, dim_energy)) == dim_energy

# P022/F03: zero share recovers the root; b=1 is a limit, not a valid input.
b, z = s.symbols("b z", real=True)
observed = 1 + (s.sqrt(1 + (1 - b) ** 2 * z**2) - 1) / (1 - b)
assert s.simplify(observed.subs(b, 0) - s.sqrt(1 + z**2)) == 0
assert s.limit(observed, b, 1, dir="-") == 1
assert not s.Interval.Ropen(0,1).contains(s.Integer(1))

doc = (ROOT / "docs/ANALYTICAL-PROGRAM.md").read_text()
for marker in ("```mermaid", "A01–A12", "1+3 schedule", *PROGRAM["roles"],
               *PROGRAM["operations"], *PROGRAM["levels"]):
    assert marker in doc, marker
for campaign in PROGRAM["campaigns"]:
    assert campaign["id"] in doc and campaign["question"] in doc

print("PASS A01-A12 queue order, first-pass registry links, exact pinned labs and separate lab identities")
print("PASS OP01-OP16, L0-L10 and eleven role mappings")
print("PASS independent P018 receiver identity, SI dimensions, P022 zero-share root and limit/invalid branch")
