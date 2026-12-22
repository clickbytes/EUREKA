"""Generate and validate the local P097 curvature route using the B06 schema."""
import json
from graphlib import TopologicalSorter
from pathlib import Path
import sys
import subprocess
from jsonschema.validators import validator_for

ROOT = Path(__file__).resolve().parents[2]
pins = json.loads((ROOT/'docs/pins.json').read_text())
path = ROOT/'integrations/feedback/session-15.seed-g.json'
sources, nodes, relations = [], [], []
context = 'context.paired'


def source(key, lab, file, locator):
    sha = pins[lab] if lab != 'EUREKA' else '2f3ff80f59625b193ce853fd73efb5bfc2cb18d8'
    sources.append(dict(id='source.'+key, title=lab, locator=locator, reading_level='extract',
                        uri=f'https://github.com/clickbytes/{lab}/blob/{sha}/{file}'))




source('seed','SEED','docs/dispersion-control.md','Root response under the norm postulate')
source('sto','SPECIAL-THEORY-OF-OBJECTIVITY','docs/moving-calorimeter.md','Matched speed absorption')
source('paired','EUREKA','experiments/R162/joint.md','Joint support')
source('cap','EUREKA','experiments/R160/dynamic.md','Tilted rest cap')
source('curvature','EUREKA','experiments/R159/proof.md','Three speed curvature')
def node(key, label, expr, src, kind='law'):
    nodes.append(dict(id=kind+'.'+key,kind=kind,label=label,meaning=label,expression=expr,
                      domains=['mechanics'],families=['mass_energy'],context=context,
                      provenance=[dict(source='source.'+src,locator=label)]))


def step(out, inputs, conditions, statement):
    relations.append(dict(id='relation.'+out,kind='derivation',label=statement,context=context,
                          inputs=['law.'+i for i in inputs.split()],outputs=['law.'+out],
                          conditions=['condition.'+i for i in conditions.split()],
                          statement=statement,scope='Conditional receiver test in R162',
                          verification=dict(status='manual_checked',method='R162 proof and exact controls',
                                            evidence=['experiments/R162/joint.md','experiments/R162/check.py']),
                          provenance=[dict(source='source.'+s,locator='Input to R162 '+out)
                                      for s in ('paired',)]))




node('root','Root law','g=r at fixed p given the norm and strict convexity','seed')
node('transfer','Matched velocity','ΔE=γQ, cΔp=γβQ','sto')
node('align','Independent channel alignment','Root law adopted, Q=ΔU, fixed β, identical system boundaries','paired','condition')
node('baseline','Closure comparison','ΔE−vΔp=rQ=gQ','cap')
step('baseline','root transfer','align','Compare fixed-speed transfer residual with the fixed-p root factor')
node('cap','Selected part','Y=rA on a tilted slice','cap')
node('curvature','Quadratic coefficient','J=2 sum Y_i/product(r_i-r_k), k distinct from i','curvature')
node('split','Shared history','Dominant split of static dust, matched ±β at 3/5,4/5,12/13 and T≥2R/c','paired','condition')
node('bound','Projection bound','abs(J_app)≤(776/135) τ_w/T for one selected state','paired')
step('bound','cap curvature','split','Maximize paired time-edge contrasts with a common tensor history')
node('test','Transfer comparison','Root reference curvature zero, exchange-only contrast bounded by sum of both endpoint budgets','paired')
step('test','baseline bound','split','Subtract two state readings under the same channel definitions')
doc = dict(schema_version='seed-g.graph/1',id='eureka.slices',title='P097 paired curvature',
           purpose='research_case',description='Local extension. Provenance cites inputs. New statements are in R162.',
           contexts=[dict(id=context,description='One rest frame. Energies in J. r is inverse Lorentz factor.')],
           nodes=nodes,relations=relations,sources=sources)
schema = json.loads(subprocess.check_output(['git','show',pins['SEED-G']+':schemas/graph.schema.json'],
                                            cwd=ROOT/'related/SEED-G'))
validator_for(schema)(schema).validate(doc)
ids = {n['id'] for n in nodes}
assert len(ids)==len(nodes)
edges = {r['outputs'][0]:r['inputs']+r['conditions'] for r in relations}
order = tuple(TopologicalSorter(edges).static_order())
assert set(order)==ids
leaves = ids-set(edges)
def reaches(given):
    seen = set(given)
    for k in order:
        if k in edges and set(edges[k])<=seen:
            seen.add(k)
    return 'law.test' in seen
assert reaches(leaves) and all(not reaches(leaves-{k}) for k in leaves)
render = json.dumps(doc,ensure_ascii=False,indent=2)+'\n'
if sys.argv[1:]==['--write']:
    path.write_text(render)
assert path.read_text()==render
print('PASS pinned SEED-G schema, reproducible DAG and',len(leaves),'single-leaf omissions')
