"""Local JSON Schema and dependency checks. No execution of upstream programs."""
from copy import deepcopy
from graphlib import TopologicalSorter
from importlib.metadata import version
import json
import subprocess
from jsonschema.validators import validator_for
from export import PATH, ROOT, render

PIN = '82e26171e497316cfe1476108a5b18db5456cf46'
assert json.loads((ROOT/'docs/pins.json').read_text())['SEED-G']==PIN
schema = json.loads(subprocess.check_output(
    ['git','show',PIN+':schemas/graph.schema.json'],cwd=ROOT/'related/SEED-G'))
Validator = validator_for(schema)
Validator.check_schema(schema)
validator = Validator(schema)


def check(doc):
    validator.validate(doc)
    ids = set()
    for part in ('sources','contexts','nodes','relations'):
        for row in doc[part]:
            if row['id'] in ids:
                raise ValueError('duplicate ID')
            ids.add(row['id'])
    sources = {i['id'] for i in doc['sources']}
    contexts = {i['id'] for i in doc['contexts']}
    nodes = {i['id']:i['kind'] for i in doc['nodes']}
    deps = {key:set() for key in nodes}
    for item in doc['nodes']+doc['relations']:
        if item['context'] not in contexts or any(p['source'] not in sources for p in item['provenance']):
            raise ValueError('unresolved provenance')
    for row in doc['relations']:
        for k in row['inputs']+row['outputs']:
            if nodes.get(k)!='law':
                raise ValueError('unresolved law')
        if any(nodes.get(k)!='condition' for k in row['conditions']):
            raise ValueError('unresolved premise')
        for k in row['outputs']:
            deps[k].update(row['inputs']+row['conditions'])
    tuple(TopologicalSorter(deps).static_order())
    # Hyperedges need ALL inputs and conditions, alternatives are disjunctive.
    def closure(given):
        known = set(given)
        while True:
            new = {k for row in doc['relations']
                   if set(row['inputs']+row['conditions'])<=known for k in row['outputs']}
            if new<=known:
                return known
            known.update(new)
    supplied = {'law.rays','condition.balance','condition.inertia','condition.network'}
    reached = closure(supplied)
    if 'law.nullspace' not in reached or 'law.absolute' in reached:
        raise ValueError('invalid difference route')
    routes = [supplied|{'condition.anchor'}, {'law.motion','condition.shell'},
              {'law.motion','law.velocity','condition.norm','condition.homogeneous'}]
    for route in routes:
        if 'law.absolute' not in closure(route):
            raise ValueError('missing absolute route')
        for item in route:
            if 'law.absolute' in closure(route-{item}):
                raise ValueError('bypassed premise in declared route')


if __name__=='__main__':
    text = PATH.read_text()
    assert render()==text
    doc = json.loads(text)
    check(doc)
    for idx,field,value in [(0,'inputs',['law.missing']),(0,'inputs',['law.loss']),
                            (0,'conditions',['condition.bogus']),(3,'conditions',[])]:
        bad = deepcopy(doc)
        bad['relations'][idx][field] = value
        try:
            check(bad)
        except ValueError:
            continue
        raise AssertionError('unsafe genealogy')
    print('PASS',doc['schema_version'],version('jsonschema'),len(doc['nodes']),'nodes',
          len(doc['relations']),'relations, three routes and four negative controls')
