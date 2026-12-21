"""Generate and validate the local P093 transfer route using the B06 schema."""
import json
from graphlib import TopologicalSorter
from pathlib import Path
import sys
import subprocess
from jsonschema.validators import validator_for

ROOT = Path(__file__).resolve().parents[2]
pins = json.loads((ROOT/'docs/pins.json').read_text())
path = ROOT/'integrations/feedback/session-07.seed-g.json'
sources, nodes, relations = [], [], []
context = 'context.transfer'


def source(key, lab, file, locator):
    sha = pins[lab] if lab != 'EUREKA' else '639f62d1fdd44cf8b1db9395e2ee8a09959996c7'
    sources.append(dict(id='source.'+key, title=lab, locator=locator, reading_level='extract',
                        uri=f'https://github.com/clickbytes/{lab}/blob/{sha}/{file}'))


source('seed','SEED','docs/dispersion-control.md','Scale derivative')
source('sto','SPECIAL-THEORY-OF-OBJECTIVITY','docs/moving-calorimeter.md','Receiver differential')
source('arm','EUREKA','papers/P070/registry.json','F01 and F03')
source('read','EUREKA','papers/P092/registry.json','F01 through F03')


def node(key, label, expr, src, kind='law'):
    nodes.append(dict(id=kind+'.'+key,kind=kind,label=label,meaning=label,expression=expr,
                      domains=['mechanics'],families=['mass_energy'],context=context,
                      provenance=[dict(source='source.'+src,locator=label)]))


def step(out, inputs, conditions, statement):
    relations.append(dict(id='relation.'+out,kind='derivation',label=statement,context=context,
                          inputs=['law.'+i for i in inputs.split()],outputs=['law.'+out],
                          conditions=['condition.'+i for i in conditions.split()],
                          statement=statement,scope='Conditional receiver test in R141',
                          verification=dict(status='manual_checked',method='R141 proof and exact controls',
                                            evidence=['experiments/R141/proof.md','experiments/R141/check.py']),
                          provenance=[dict(source='source.'+s,locator='Input to R141 '+out)
                                      for s in ('seed','arm','sto','read')]))


node('root','Homogeneous scale derivative','F=sqrt(M²+p²c²), F_M=M/F','seed')
node('shell','Shifted receiver','H=U-M+F, K=F-M','arm')
node('sr','Calorimeter benchmark','dE=v dp+dU/gamma, M=U','sto')
node('slope','Additional fixed slope','dM=lambda dU, lambda>0','arm','condition')
node('meter','Additional coupling per state','Y=C+G H_U, stable G>0','read','condition')
node('inputs','Independent preparations','Q=U2-U1>0, same energy scale for a,b,Q','arm','condition')
node('domain','Ordered trace and positive branch','0<a<b, u>v>w, B=b(u-v)-a(u-w)>0','read','condition')
node('partial','Derivative at fixed p','H_U=1-lambda+lambda M/(M+K)','arm')
step('partial','root shell','slope','Differentiate and retain the additive term')
node('loss','Rest loss','u-Y(K)=G lambda K/(M+K)','read')
step('loss','partial','meter','Subtract the same rest reading within each trace')
node('inverse','Paired inversion','M=N/B, N=ab(v-w)','read')
step('inverse','loss','domain','Divide the two positive losses and solve for M')
node('test','Test agreement with standard transfer','Z=N2 B1-N1 B2-Q B1 B2=Q B1 B2(lambda-1)','arm')
step('test','inverse sr','inputs slope','Compare the independently recovered slope to the SR benchmark')
doc = dict(schema_version='seed-g.graph/1',id='eureka.transfer',title='P093 transfer residual',
           purpose='research_case',description='Local extension. Provenance cites inputs. New statements are in R141.',
           contexts=[dict(id=context,description='One lab. M,U,K,Q in J. SR is the comparator only.')],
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
