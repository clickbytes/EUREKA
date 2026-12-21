"""Exact regression for the positive monomial inverse."""
from pathlib import Path
import sys
import copy
import sympy as s

sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'tools'))
from analytical import data
from inference import infer

registry = data()
a,b,f = 'PHY.SR.ENERGY.001','PHY.GR.RADIUS.001','PHY.UNITS.FORCE.001'
case = infer(registry,'E0',['c','G','rs'],[a,b,f])
assert case['identified_without']=={a:False,b:False,f:True}
assert case['expression']=='c**4*rs/(2*G)'
assert case['sensitivities']['rs']=='c**4/(2*G)'
assert infer(registry,'E0',['FP','rs'],[a,b,f])['expression']=='FP*rs/2'
assert infer(registry,'rs',['E0','FP'],[a,b,f])['expression']=='2*E0/FP'
for target,given,keys in [('E0',['rs','G'],[a,b]),('p',['rs','c','G'],[a,b]),('m',['E0'],[a])]:
    hit = infer(registry,target,given,keys)
    w = hit['exponents']
    assert not hit['identified'] and w[target]!=0 and not set(w)&set(given)
    for k in keys:
        assert sum(w.get(v,0)*n for v,n in registry['equations'][k]['powers'].items())==0
d = copy.deepcopy(registry)
d['equations']['DUP'] = dict(d['equations'][a],ratio=[2,1])
for target,given,keys in [('E0',['E0'],[a]),('m',[],[a,'DUP']),('m',['-1'],[a]),('m',[],[a,a])]:
    try:
        infer(d,target,given,keys)
    except ValueError:
        continue
    raise AssertionError('unsafe inverse')
d['equations'][a]['kind']='hypothesis'
assert infer(d,'E0',['rs','FP'],[a,b,f])['derivation']['hypothetical']
print('PASS exact inverse, omission, sensitivities, scaling witnesses, inconsistent equations and status')
