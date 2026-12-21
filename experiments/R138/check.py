"""Finite exact logical enumeration on the pinned A01 local graph."""
from itertools import combinations, product
from pathlib import Path
import json
import sympy as s

graph = json.loads((Path(__file__).resolve().parents[2]/'integrations/feedback/a01.seed-g.json').read_text())
rules = [(frozenset(r['inputs']+r['conditions']),r['outputs'][0]) for r in graph['relations']]
leaves = {n['id'] for n in graph['nodes']}-{o for _,o in rules}
target = 'law.absolute'


def minimal(sets):
    return {a for a in sets if not any(b<a for b in sets)}


def supports(key):
    if key in leaves:
        return {frozenset([key])}
    return minimal({frozenset().union(*parts) for inputs,o in rules if o==key
                    for parts in product(*(supports(k) for k in inputs))})


def reaches(given):
    known = set(given)
    while True:
        new = {o for inputs,o in rules if inputs<=known}
        if new<=known:
            return target in known
        known.update(new)


allsets = [frozenset(c) for i in range(len(leaves)+1) for c in combinations(sorted(leaves),i)]
paths = supports(target)
cuts = minimal({d for d in allsets if not reaches(leaves-d)})
assert len(leaves)==10 and len(allsets)==1024
assert paths==minimal({d for d in allsets if reaches(d)})
assert sorted(map(len,paths))==[2,4,5]
assert not set.intersection(*(set(p) for p in paths)) and not reaches(set())
assert cuts==minimal({d for d in allsets if all(d&p for p in paths)})
assert sorted(map(len,cuts))==[2]*5+[3]*15
assert not reaches({'law.motion'}) and not reaches({'law.rays'})
z,k,a,S,B = s.symbols('z k a S B',positive=True)
f = 1+s.log(s.cosh(z))
assert s.diff(f,z,2).subs(z,0)==1
norm = f.diff(z)**2+(f-z*f.diff(z))**2-1
assert s.series(norm,z,0,6).removeO()==z**4/12
D = lambda t: 1/s.sqrt(1+k**2*t**2)
assert D(a*z)==D(z).subs(k,k*a)
r = lambda t:B+S*D(t)
assert s.factor((r(0)-r(z))/(r(0)-r(2*z))-(1-D(z))/(1-D(2*z)))==0
print('PASS 1024 subsets, supports 2/4/5, cuts 5 pairs + 15 triples, curvature and calibration')
