"""Independent exact linear feasibility checks for share_interval at selected r values."""
from fractions import Fraction as Q
import subprocess
from share import share_interval


def smt_q(x):
    x = Q(x)
    if x.denominator == 1:
        return str(x.numerator)
    return f'(/ {x.numerator} {x.denominator})'


def exact_lp_sat(boxes, union, intersection, r):
    """Use local Z3 QF_LRA on the fixed-r action equations, with strict positivity."""
    xs = tuple(Q(lo) for lo, hi in boxes)
    assert all(lo == hi for lo, hi in boxes), 'controls use exact constituent ratios'
    ul, uh = map(Q, union)
    dl, dh = map(Q, intersection)
    r = Q(r)
    n = len(xs)
    w = [f'w{i}' for i in range(n)]
    c, t = 'c', 't'  # c=r*h, t common positive slack
    C = 1 + (n - 1) * r
    smt = ['(set-logic QF_LRA)']
    for var in [*w,c,t]: smt.append(f'(declare-const {var} Real)')
    smt += [f'(assert (= (+ {" ".join(w)}) {smt_q(C)}))',
            f'(assert (> {t} 0))',f'(assert (<= {t} 1))']
    for wi in w:
        smt.append(f'(assert (>= (- {wi} {smt_q(r)}) {t}))')
    for x, wi in zip(xs,w):
        smt.append(f'(assert (>= (- (* {smt_q(x)} {wi}) {c}) {t}))')
    smt += [f'(assert (>= {c} {t}))',
            f'(assert (>= {c} {smt_q(dl*r)}))',
            f'(assert (<= {c} {smt_q(dh*r)}))']
    u = f'(- (+ {" ".join(f"(* {smt_q(x)} {wi})" for x,wi in zip(xs,w))}) (* {n-1} {c}))'
    smt += [f'(assert (>= {u} {smt_q(ul)}))',f'(assert (<= {u} {smt_q(uh)}))','(check-sat)']
    run = subprocess.run(['z3','-in','-smt2'],input='\n'.join(smt)+'\n',text=True,capture_output=True,check=True)
    return run.stdout.strip().splitlines()[0]


def main():
    cases = [
        ('n3 mixed', [(1,1),(4,4),(4,4)], (6,6), (1,1), [Q(1,2),Q(2,3),Q(4,5),Q(9,10)]),
        ('n3 equal', [(2,2)]*3, (3,3), (1,1), [Q(1,4),Q(1,2),Q(3,4)]),
        ('n4 varied', [(1,1),(2,2),(3,3),(5,5)], (4,4), (Q(1,2),Q(3,2)), [Q(1,5),Q(1,2),Q(4,5)]),
        ('n5 ties', [(1,1),(1,1),(3,3),(3,3),(6,6)], (7,7), (1,2), [Q(1,10),Q(1,3),Q(2,3),Q(9,10)]),
    ]
    tests=0
    for name,boxes,union,inter,rs in cases:
        interval=share_interval(boxes,union,inter)
        print(f'{name}: returned r interval = {interval}')
        for r in rs:
            status=exact_lp_sat(boxes,union,inter,r)
            feasible=status=='sat'
            predicted=interval is not None and interval.contains(r)
            assert feasible==predicted,(name,r,status,interval)
            print(f'  r={r}: exact QF_LRA={status}; share_interval.contains={predicted}')
            tests+=1
    print(f'PASS {tests} exact rational fixed-r LP comparisons across n=3,4,5')

if __name__=='__main__': main()
