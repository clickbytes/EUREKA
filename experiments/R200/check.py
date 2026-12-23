"""Replay independent witnesses and the exact joint intersection."""
from pathlib import Path
import subprocess
import sys
import sympy as sp
from joint import solve, uniform_boxes, clip_parameter

ROOT = Path(__file__).resolve().parents[2]
for script in ('F01-F05.py', 'F02-F03.py', 'F04.py'):
    subprocess.run([sys.executable, str(Path(__file__).with_name(script))], cwd=ROOT, check=True)


def require_case(columns, q, actual, relaxed=None):
    boxes = uniform_boxes(columns, q)
    witness = solve(boxes)
    assert (witness is not None) == actual, (columns, q)
    if relaxed is not None:
        assert (solve(boxes, relaxed=True) is not None) == relaxed
    if witness is not None:
        order, (alpha, beta, counts, r1, r2) = witness
        assert alpha > 0 and beta > 0 and r1 > 0 and r2 > 0
        for row, box in zip(counts, boxes):
            assert all(lo <= val <= hi for val,(lo,hi) in zip(row,box))
            assert sp.simplify(row[2]-alpha*row[0]-beta*row[1]) == 0
        for u,v,w in zip(*counts):
            assert sp.simplify(r1*u+r2*v-w) == 0
        return order


obstruction = [(1,1,2), (1,2,3), (1,3,4)]
good = [(1,1,2), (1,2,3), (2,3,5)]
triple = [(1,1,2), (1,3,sp.Rational(7,2)), (1,2,3)]
tie = [(1,1,2), (1,1,2), (1,4,5)]
hard = [(1,1,3), (1,2,1), (1,8,1)]
assert require_case(good, 1, True) == (0,2,1)
assert require_case((good[1],good[0],good[2]), 1, True) == (1,2,0)
require_case(obstruction, 1, False, False)
require_case(obstruction, sp.sqrt(sp.Rational(3,2)), False, True)
require_case(obstruction, sp.Rational(5,4), True)
require_case(triple, 1, False)
require_case(triple, sp.sqrt(sp.Rational(12,11)), True, True)
require_case(tie, sp.Rational(19,10), False)
assert require_case(tie, 2, True, True) is None  # common point branch
require_case(hard, sp.Rational(9,4), False, False)
require_case(hard, sp.real_root(12,3), False, True)
require_case(hard, sp.Rational(23,10), True)

# Review found structural equality is insufficient for algebraically equal roots.
x = sp.sqrt(3+2*sp.sqrt(2))/4
y = (1+sp.sqrt(2))/4
assert clip_parameter([(-x,1-x,True),(y,y-1,False)]) is None
assert clip_parameter([(-x,1-x,False),(y,y-1,False)]) is not None
print('PASS R200 joint linear reconstruction, exact strict/tie/cubic contacts and algebraic root regression')
