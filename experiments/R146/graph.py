"""Generate and validate the local P094 calibration route using the B06 schema."""
import json
from graphlib import TopologicalSorter
from pathlib import Path
import sys
import subprocess
from jsonschema.validators import validator_for

ROOT = Path(__file__).resolve().parents[2]
pins = json.loads((ROOT/'docs/pins.json').read_text())
path = ROOT/'integrations/feedback/session-09.seed-g.json'
sources, nodes, relations = [], [], []
context = 'context.paired'


def source(key, lab, file, locator):
    sha = pins[lab] if lab != 'EUREKA' else '21926ab0b498af5620edf339cf7b96ff7f81ef3d'
    sources.append(dict(id='source.'+key, title=lab, locator=locator, reading_level='extract',
                        uri=f'https://github.com/clickbytes/{lab}/blob/{sha}/{file}'))



source('seed','SEED','docs/dispersion-control.md','Root and fixed momentum derivative')
source('tm','time-matters','proofs/D1-068.md','Normalized first-order process line')
source('input','EUREKA','experiments/R145/proof.md','Section 5, gap map')
source('paired','EUREKA','experiments/R146/proof.md','One reference triple')
def node(key, label, expr, src, kind='law'):
    nodes.append(dict(id=kind+'.'+key,kind=kind,label=label,meaning=label,expression=expr,
                      domains=['mechanics'],families=['mass_energy'],context=context,
                      provenance=[dict(source='source.'+src,locator=label)]))


def step(out, inputs, conditions, statement):
    relations.append(dict(id='relation.'+out,kind='derivation',label=statement,context=context,
                          inputs=['law.'+i for i in inputs.split()],outputs=['law.'+out],
                          conditions=['condition.'+i for i in conditions.split()],
                          statement=statement,scope='Conditional receiver test in R146',
                          verification=dict(status='manual_checked',method='R146 proof and exact controls',
                                            evidence=['experiments/R146/proof.md','experiments/R146/check.py']),
                          provenance=[dict(source='source.'+s,locator='Input to R146 '+out)
                                      for s in ('paired',)]))



node('factor','Inner root response','F=sqrt(M²+(pc)²), D=F_M=M/F','seed')
node('share','Normalized process','R=b+(1-b)D_walk','tm')
node('link','Extra coupling and detector','D_walk=D, 0<=b<1, Y=A0+G R, G>0 stable','paired','condition')
node('map','Independent gap display','X=rK/(1+hK), t=h/r, K=F-M','input')
node('dial','Shared paired settings','pc=ρx, r and ρ positive, independent work at same event','paired','condition')
node('domain','Strict domain','0<a<b_gap<=L, rest observed, positive line intercept, -d<t<1/L','paired','condition')
node('loss','Common rest loss','W=Y(0)-Y=G(1-b)K/(M+K)','paired')
step('loss','factor share','link','Absorb the normalized process share into detector gain')
node('line','Measured slope','X/W=A(1+dX), d=1/(rM)-t','paired')
step('line','loss map','domain','Use two distinct positive settings and the same rest reading')
node('shell','Scaled shell','C x²=Z(Z+2rM), Z=X/(1-tX), C=(rρ)²','paired')
step('shell','factor map','dial','Eliminate true work from the paired row')
node('test','Monotone dial ratio','Vj=2+(d-t)j, Uj=1-tj. d log R/dt=2(b_gap-a)(1/(Ua Ub)-1/(Va Vb))>0','paired')
step('test','line shell','domain','Divide the two shell rows and differentiate. At most one t survives')
doc = dict(schema_version='seed-g.graph/1',id='eureka.paired',title='P094 paired calibration',
           purpose='research_case',description='Local extension. Provenance cites inputs. New statements are in R146.',
           contexts=[dict(id=context,description='One lab. M,K,X in J. Dial x dimensionless. b_gap denotes the larger gap.')],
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
