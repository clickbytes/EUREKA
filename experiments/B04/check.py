"""Engineering regression for guarded recipe selection and frozen closure."""
from pathlib import Path
import sys
import subprocess
from types import SimpleNamespace
import sympy as s

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
import transform as t


def reject(fn,*args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError('unexpected acceptance')


recipes, manifest = t.load()
nodes = t.catalog()
pins = t.read(ROOT/'docs/pins.json')
assert len(recipes)==40 and {r['operation'] for r in recipes.values()}==t.OPERATIONS
for name,module in t.FAMILIES.items():
    first = [r['key'] for r in module.RECIPES[:5]]
    assert len(t.select(recipes,first))==5
    path = 'paths' if name=='phase' else name
    subprocess.run([sys.executable, f'experiments/B04/{path}_check.py'],check=True,cwd=ROOT)
for key,r in recipes.items():
    assert t.execute(r,manifest[key])==t.execute(r,manifest[key])
    assert t.select(recipes,[key],r['operation'],r['inputs'])==[r]
key = 'energy.kinetic_law'
recipe = recipes[key]
ids = recipe['inputs']
for keys in ([],[key,key],['unknown'],[key,'clock.rate'],['clock.dimensions','clock.eliminate']):
    reject(t.select,recipes,keys)
reject(t.select,recipes,[key],'junk')
reject(t.select,recipes,[key],None,list(reversed(ids)))
for inputs in [[],[ids[0]],ids[:1]*2,['P000/F00']]:
    reject(t.index,nodes,{'energy':SimpleNamespace(RECIPES=[dict(recipe,inputs=inputs)])})
for value in (s.oo, s.nan, '1+1', True, s.Float(0)):
    reject(t.exact,value)
reject(t.execute,dict(recipe,compute=lambda:(s.Integer(1),{'wrong':s.Integer(1)})),'bad')
for field in ('expression','premise'):
    source = next(k for k,v in t.closure(nodes,ids).items() if field in v)
    altered = {**nodes,source:{**nodes[source],field:'__import__("fail")'}}
    assert t.fingerprint(altered,recipes,pins)[key]!=manifest[key]
assert t.fingerprint(nodes,recipes,{**pins,'SEED':'changed'})!=manifest
print('PASS frozen closures, 40 deterministic controls, 15 operation labels and negative checks')
