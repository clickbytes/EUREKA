"""Optional R214 direct rational constraints, grid frozen in 9f4ebc2."""
from collections import Counter
from itertools import combinations_with_replacement, product
import subprocess

from masks import projected_fit, recover


def audit(k):
    # Piece order deliberately differs from the solver for the pair arm.
    pieces = "0123" if k == 3 else "012345"
    windows = ("03", "13", "23", pieces) if k == 3 else ("045", "135", "234", pieces)
    boxes = list(combinations_with_replacement(range(1, 5), 2))
    systems = list(product(combinations_with_replacement(boxes, 3), boxes))
    counts = Counter()
    code = ["(set-logic QF_LRA)"]
    for i in pieces:
        for v in ("a"+i, "b"+i):
            code += [f"(declare-const {v} Real)", f"(assert (> {v} 0))"]
    for j, mask in enumerate(windows):
        for v in "ab":
            terms = " ".join(v+i for i in mask)
            code.append(f"(define-fun {v}_{j} () Real (+ {terms}))")
    code.append("(assert (= a_3 1))")
    for local, union in systems:
        code.append("(push)")
        for i, (low, high) in enumerate((*local, union)):
            code.extend([f"(assert (<= (* {low} a_{i}) b_{i}))",
                         f"(assert (<= b_{i} (* {high} a_{i})))"])
        code.extend(["(check-sat)", "(pop)"])
    proc = subprocess.run(["z3", "-in", "-smt2"], input="\n".join(code)+"\n",
                          capture_output=True, text=True, check=True)
    for (local, union), answer in zip(systems, proc.stdout.splitlines(), strict=True):
        expected = projected_fit(local, union, k)
        if answer != ("sat" if expected else "unsat"):
            raise AssertionError((k, local, union, answer, expected))
        counts[answer] += 1
        if expected and all(a == b for a, b in (*local, union)):
            obs = [(1, a, 1+a) for a, _ in (*local, union)]
            parts, gains = recover(obs, 1, 1, k)
            if k == 2:
                parts = parts[:3] + parts[3:][::-1]
            assert min(min(p) for p in parts) > 0 and min(gains) > 0
            for mask, gain, row in zip(windows, gains, obs, strict=True):
                a, b = [gain * sum(parts[int(i)][c] for i in mask) for c in (0, 1)]
                assert (a, b, a+b) == row
            counts["exact_recoveries"] += 1
    assert len(systems) == 2200
    print("PASS k =", k, len(systems), "projected systems", dict(counts))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the witness comparisons")
    for arm in (2, 3):
        audit(arm)
