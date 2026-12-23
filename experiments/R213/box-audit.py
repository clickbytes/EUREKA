"""Optional exact audit of all three-window projected boxes in amendments 4b04d9b and fde0d01.

Use independent, positive exclusive A and B actions and two common
actions. Union A is one. Ask Z3 about both the strict system and its
nonnegative relaxation, without using the eliminated share inequalities.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, product
import subprocess

from share import share_interval


def number(x):
    x = Fraction(x)
    return f"(/ {x.numerator} {x.denominator})"


def bound(pair, a, b):
    lo, hi = pair
    return f"(and (<= (* {lo} {a}) {b}) (<= {b} (* {hi} {a})))"


def batch(local, boxes):
    variables = "r c a0 b0 a1 b1 a2 b2".split()
    code = ["(set-logic QF_LRA)"]
    for var in variables:
        code.extend([f"(declare-const {var} Real)", f"(assert (>= {var} 0))"])
    code.append("(assert (= (+ r a0 a1 a2) 1))")
    strict = "(and " + " ".join(f"(> {var} 0)" for var in variables) + ")"
    for i, pair in enumerate(local):
        code.append(f"(assert {bound(pair, f'(+ r a{i})', f'(+ c b{i})')})")
    queries, counts = [], Counter()

    def ask(label, condition, expected=True):
        code.extend(["(push)", f"(assert {condition})", "(check-sat)", "(pop)"])
        queries.append((union, common, answer, label, "sat" if expected else "unsat"))

    for union, common in product(boxes, [None, *boxes]):
        code.extend(["(push)", f"(assert {bound(union, '1', '(+ c b0 b1 b2)')})"])
        if common is not None:
            code.append(f"(assert {bound(common, 'r', 'c')})")
        answer = share_interval(local, union, common)
        if answer is None:
            counts["empty"] += 1
            ask("empty", strict, False)
        else:
            lo, hi, left, right = answer
            if lo > hi or (lo == hi and not (left and right)):
                raise ValueError((local, union, common, answer))
            counts["singleton" if lo == hi else ("[" if left else "(") + ("]" if right else ")")] += 1
            ask("interior", f"(and {strict} (= r {number((lo+hi)/2)}))")
            ask("outside", f"(and {strict} (or (< r {number(lo)}) (> r {number(hi)})))", False)
            for name, value, closed in (("left", lo, left), ("right", hi, right)):
                equality = f"(= r {number(value)})"
                ask(name + " limit", equality)
                ask(name + " attained", f"(and {strict} {equality})", closed)
        code.append("(pop)")
    proc = subprocess.run(["z3", "-in", "-smt2"], input="\n".join(code)+"\n",
                          capture_output=True, text=True, check=True)
    for result, query in zip(proc.stdout.splitlines(), queries, strict=True):
        if result != query[-1]:
            raise AssertionError((local, query, result))
    return counts, len(queries)


def audit(grid, size):
    print("Endpoint grid", grid)
    boxes = list(combinations_with_replacement(grid, 2))
    total, calls = Counter(), 0
    for local in combinations_with_replacement(boxes, 3):
        counts, tests = batch(local, boxes)
        total.update(counts)
        calls += tests
    if sum(total.values()) != size:
        raise AssertionError(total)
    print("Share intervals:", dict(sorted(total.items())))
    print("PASS", sum(total.values()), "box systems,", calls, "exact linear feasibility queries")

    return total


if __name__ == "__main__":
    audit([1, 2, 4], 2352)
    result = audit([1, 2, 3, 4], 24200)
    if not all(result[key] for key in ("empty", "()", "(]", "[)", "singleton")):
        raise AssertionError(result)
