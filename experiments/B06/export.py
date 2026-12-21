"""Generate a local A01 genealogy. No network or upstream execution."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PATH = ROOT/'integrations/feedback/a01.seed-g.json'
REPO = 'https://github.com/clickbytes/'
BASE = REPO+'EUREKA/blob/b74aa41f18d7c8542afb976dcbc59ba8ee30040d/'
PROOF = REPO+'EUREKA/blob/18bc6d1f028c2cf21e8397bad7dbd3399efe0bcf/experiments/R127/proof.md'
SOURCES = {
    'translation': ('Einstein, September 1905, English translation',
                    'https://www.fourmilab.ch/etexts/einstein/E_mc2/www/index.html',
                    '1923 translation, balances to mass loss'),
    'pilot': ('P001 rev 2',BASE+'papers/P001/registry.json','A01 curvature, A03 shell, A08 inertia, F08 and F09'),
    'seed': ('SEED dispersion control',REPO+'SEED/blob/04680c8c23ed664c83dd51f4ec4219f6e90e0322/docs/dispersion-control.md',
             'Separate inputs from consequences'),
    'extension': ('R127 transition network',PROOF,'F01 through F05'),
}


def graph():
    context = 'context.rest_energy'
    nodes,relations = [],[]
    def cite(src):
        return [dict(source='source.'+src,locator=SOURCES[src][2])]
    def node(key,label,expr,src='extension',kind='law'):
        nodes.append(dict(id=kind+'.'+key,kind=kind,label=label,context=context,meaning=label,
                          domains=['mechanics'],families=['mass_energy'],expression=expr,provenance=cite(src)))
    def require(k,title,expr,src='extension'):
        node(k,title,expr,src,'condition')
    def edge(key,args,conditions,out,statement,scope,verified=False,src='extension'):
        verification=dict(status='symbolic_checked' if verified else 'manual_checked',
                          method='Exact controls with scoped proof' if verified else 'Read against stated premises',
                          evidence=['R127/check.py and proof.md'] if verified else [SOURCES[src][2]])
        relations.append(dict(id='relation.'+key,kind='derivation',label=statement,context=context,
                              inputs=['law.'+i for i in args],conditions=['condition.'+i for i in conditions],
                              outputs=['law.'+out],statement=statement,scope=scope,verification=verification,
                              provenance=cite(src)))
    node('rays','Energy of the two boosted pulses','L± = gamma L (1 ± beta cos(phi))/2','translation')
    require('balance','No recoil, two balances, same additive convention','U_i-U_f=L, H_j-U_j=K_j+C','translation')
    node('kinetic','Matched speed kinetic difference','K_i-K_f=(gamma-1)L','translation')
    edge('subtract',['rays'],['balance'],'kinetic','Sum the two rays and subtract the rest balance.',
         'Same emitter speed on both sides, no external work.',True)
    require('inertia','Low-speed definition of inertial mass','K_j=m_j v²/2+o(v²)','pilot')
    node('loss','Positive mass loss','m_i-m_f=L/c²','pilot')
    edge('limit',['kinetic'],['inertia'],'loss','Compare coefficients at zero speed.',
         'Mass differences only.',True)
    require('network','Finite additive endpoint network','D incidence, SU=SM after all external corrections, additive endpoints')
    node('nullspace','Admissible differences from inertial energies','d=U-mc², Dd=Sd=0')
    edge('network',['loss'],['network'],'nullspace','Stack the transition and reaction rows.',
         'Only include reactions with independently justified balances.')
    require('anchor','Independent absolute anchors agreeing with zero defect','Ad=0 and rank([D;S;A])=n')
    node('absolute','Absolute rest-energy normalization','U=mc²')
    edge('anchored',['nullspace'],['anchor'],'absolute','Trivial nullspace removes all offsets.',
         'Positive feasible states and zero-compatible absolute anchors.')
    node('motion','Hamiltonian inertial curvature','1/m=Hpp(0)','pilot')
    node('velocity','Hamiltonian velocity','v=dH/dp','seed')
    require('shell','Positive four-vector shell for the assigned energy','H²=(pc)²+U², H>0','pilot')
    edge('shell_curvature',['motion'],['shell'],'absolute','Differentiate the positive energy shell twice.',
         'Positive shell as an added premise. This step does not derive four-vector covariance.',True)
    require('homogeneous','One common homogeneous family','H=U f(pc/U), f(0)=1, f″>0','seed')
    require('norm','Additional SEED response norm','(f′)²+(f-zf′)²=1','seed')
    node('root','Selected homogeneous function','f=sqrt(1+z²)','seed')
    edge('norm',['velocity'],['homogeneous','norm'],'root','Differentiate the norm and apply the rest value.',
         'Hamiltonian branch with strict convexity.',False,'seed')
    edge('curvature',['root','motion'],['homogeneous'],'absolute','Compute f″(0)=1 and invert curvature.',
         'A sufficient normalization route. Full norm is stronger than needed.',True)
    return dict(schema_version='seed-g.graph/1',id='eureka.a01',title='What fixes the energy zero?',
                purpose='research_case',description='Three alternative derivations of absolute normalization, with a shared difference obstruction.',
                sources=[dict(id='source.'+k,title=t,uri=u,locator=l,reading_level='extract')
                         for k,(t,u,l) in SOURCES.items()],
                contexts=[dict(id=context,description='One inertial lab. Energies in J, mass kg, speed m/s. Distinct assumptions label alternative derivations.')],
                nodes=nodes,relations=relations)


def render():
    return json.dumps(graph(),ensure_ascii=False,indent=2)+'\n'


if __name__=='__main__':
    PATH.write_text(render(),encoding='utf-8')
