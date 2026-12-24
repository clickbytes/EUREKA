"""R257/F02: counts by class, the range over conventions, and the same eleven cases as R231."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from subs import (P, LAWS, USED, SUB, KEPT, MATERIAL, ROOT, CLASSES, used_in, counts,
                  laws_and_symmetries)

# refused at the high end: every priced substitution and the contested ones, CNH with ONE
CONTESTED = {k for k, v in SUB.items() if v[1] in ("priced", "R231c")}
# class readings only. No step joins two sentences, adds a clause or weakens a case statement.
LOW_STEPS = [
    ("SCL and NOF read as regime clauses", "SCL NOF"),
    ("material and sample clauses read as domain", " ".join(MATERIAL)),
    ("EQW read as a preparation", "EQW"),
    ("IEO read as a statement about the state", "IEO"),
]
HIGH_CLASS = [("UNQ read as a group property", "UNQ"), ("CEL, KER, STR, REG read as laws", "CEL KER STR REG")]
# not counted: joined sentences (TRV, WHL), an added clause (BOR), a weakened statement (FLX)
NOT_COUNTED = "TRV WHL BOR FLX".split()
UNEXAMINED_LOW, UNEXAMINED_HIGH = "GDC ONF QFD".split(), "NMM LIN GAL".split()
first = [f"FR{i:02d}" for i in range(1, 12)]


def eleven():
    used = used_in(first)
    # R231's derivations (FLX and MES included: FR34, FR19, FR30 are not among the eleven), DGE2 <- DIM
    out = used & set("BOO GLO ONE WAV LGT MES DIV SRE TOR PFF FLX ALG SRC MUL DGE2".split())
    assert "ZLA" not in used and "FR34" not in first
    return used, out, (used - out) | {"ZLA"}  # ZLA stands for R231's added clause WSF


def table():
    head = laws_and_symmetries(KEPT)
    rows = [("listed", head)]
    low = set(KEPT)
    for name, keys in LOW_STEPS:
        step = set(keys.split())
        assert step <= low and all(P[k]["class"] in ("law", "symmetry") for k in step), name
        low -= step
        rows.append((name, laws_and_symmetries(low)))
    high = laws_and_symmetries(USED - (set(SUB) - CONTESTED))
    rows.append(("priced and contested substitutions refused", high))
    for name, keys in HIGH_CLASS:
        step = keys.split()
        assert all(k in KEPT and P[k]["class"] not in ("law", "symmetry") for k in step), name
        high += len(step)
        rows.append((name, high))
    return head, laws_and_symmetries(low), high, rows


def main():
    assert (len(USED), counts(USED)) == (219, (91, 21, 86, 21))
    assert (len(KEPT), counts(KEPT)) == (182, (68, 13, 84, 17))
    head, low, high, rows = table()
    assert (head, low, high) == (81, 70, 106), (head, low, high)
    assert low - len(NOT_COUNTED) == 66
    # Bell premises and quantum premises: OIN fails in quantum theory with lambda = psi
    assert {"OIN", "PIN", "SET", "POS", "SVO", "CND"} <= KEPT and laws_and_symmetries(KEPT - {"OIN"}) == 80
    # readings of the same kind that neither end takes (second review)
    assert {P[k]["class"] for k in UNEXAMINED_LOW} == {"law"} and set(UNEXAMINED_LOW) <= KEPT
    assert {P[k]["class"] for k in UNEXAMINED_HIGH} == {"domain"} and set(UNEXAMINED_HIGH) <= KEPT
    assert (low - len(UNEXAMINED_LOW), high + len(UNEXAMINED_HIGH)) == (67, 109)
    used, out, after = eleven()
    assert (len(used), counts(used)) == (79, (32, 10, 24, 13))
    assert (len(after), counts(after)) == (67, (22, 9, 24, 12))
    old = json.loads((ROOT / "experiments/R231/ledger-snapshot.json").read_text())["laws"]
    before = {p for c in old.values() for p, v in c["verdicts"].items() if v[0] != "REDUNDANT"}
    assert len(before) == 65 and before - used == {"GLO", "ONE"} and len(used - before) == 16
    added = {p for p in after & (used - before) if P[p]["class"] in ("law", "symmetry")}
    assert added == {"PHM", "MIN", "CTX", "CTV", "REV"} and 26 + len(added) == 31
    # the list is not jointly satisfiable as exact statements: K > 0 and K = 0
    assert "FIN" in KEPT and "GAL" in KEPT
    for row in rows:
        print(row)
    print("final list:")
    for cl in CLASSES:
        keys = [p for p in P if p in KEPT and P[p]["class"] == cl]
        print(cl, len(keys), " ".join(keys))
    print("PASS F02")


if __name__ == "__main__":
    main()
