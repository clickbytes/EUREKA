"""Generate and validate the local P096 calibration route using the B06 schema."""
import json
from graphlib import TopologicalSorter
from pathlib import Path
import sys
import subprocess
from jsonschema.validators import validator_for

ROOT = Path(__file__).resolve().parents[2]
pins = json.loads((ROOT/'docs/pins.json').read_text())
path = ROOT/'integrations/feedback/session-10.seed-g.json'
sources, nodes, relations = [], [], []
context = 'context.paired'


def source(key, lab, file, locator):
    sha = pins[lab] if lab != 'EUREKA' else 'b4c97549dafda51cc6d42160baf4b08ba70634c1'
    sources.append(dict(id='source.'+key, title=lab, locator=locator, reading_level='extract',
                        uri=f'https://github.com/clickbytes/{lab}/blob/{sha}/{file}'))



source('seed','SEED','docs/dispersion-control.md','Root and fixed momentum derivative')
source('tm','time-matters','proofs/D1-068.md','Normalized first-order process line')
source('input','EUREKA','experiments/R145/proof.md','Section 5, gap map')
source('paired','EUREKA','experiments/R151/proof.md','Shared reference box')
def node(key, label, expr, src, kind='law'):
    nodes.append(dict(id=kind+'.'+key,kind=kind,label=label,meaning=label,expression=expr,
                      domains=['mechanics'],families=['mass_energy'],context=context,
                      provenance=[dict(source='source.'+src,locator=label)]))


def step(out, inputs, conditions, statement):
    relations.append(dict(id='relation.'+out,kind='derivation',label=statement,context=context,
                          inputs=['law.'+i for i in inputs.split()],outputs=['law.'+out],
                          conditions=['condition.'+i for i in conditions.split()],
                          statement=statement,scope='Conditional receiver test in R151',
                          verification=dict(status='manual_checked',method='R151 proof and exact controls',
                                            evidence=['experiments/R151/proof.md','experiments/R151/check.py']),
                          provenance=[dict(source='source.'+s,locator='Input to R151 '+out)
                                      for s in ('paired',)]))



node('factor','Inner root response','F=sqrt(M²+(pc)²), D=F_M=M/F','seed')
node('share','Normalized process','R=b+(1-b)D_walk','tm')
node('link','Extra coupling and detector','D_walk=D, 0<=b<1, Y=A0+G R, G>0 stable','paired','condition')
node('map','Independent gap display','X=rK/(1+hK), t=h/r, K=F-M','input')
node('dial','Shared paired settings','pc=ρx, r and ρ positive, independent work at same event','paired','condition')
node('domain','Bounded records','Four-work box R151, w below first fold, single reference error <= epsilon','paired','condition')
node('loss','Common rest loss','W=Y(0)-Y=G(1-b)K/(M+K)','paired')
step('loss','factor share','link','Absorb the normalized share into detector gain')
node('shell','Scaled shell','C x²=Z(Z+2rM), Z=X/(1-tX)','paired')
step('shell','factor map','dial','Eliminate work in each paired row')
node('pair','Divided difference','P=(1-at)(1-b_gap t)(k/b_gap-j/a-t(k-j))/(b_gap-a)=1/C','paired')
step('pair','shell','domain','Subtract shell rows after division by Z and impose the common P')
node('rest','Rest interpolation','R=u(1+2(y-u)/(u²-y))/(u-1), sqrt(y)<u<y','paired')
step('rest','loss pair','domain','Interpolate two responses with y=k/j and u=Z_far/Z_near')
node('test','Reference tolerance','2 epsilon < R_minus(D)-R_plus(D)','paired')
step('test','rest pair','domain','Use certified derivative signs to attain both inner endpoints at D')
doc = dict(schema_version='seed-g.graph/1',id='eureka.workbox',title='P096 paired calibration',
           purpose='research_case',description='Local extension. Provenance cites inputs. New statements are in R151.',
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
