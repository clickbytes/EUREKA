"""Analytical entry point. Symbolic and metadata checks only."""
from copy import deepcopy
from pathlib import Path
import sys
import subprocess

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
import analytical as a


def reject(fn,*args):
    try:
        fn(*args)
    except (ValueError, KeyError):
        return
    raise AssertionError(f'negative control accepted by {fn}')


def main():
    if not __debug__:
        raise RuntimeError('checks require Python assertions')
    for test in ('sources_check.py','program_check.py','clock_check.py','inference/check.py'):
        subprocess.run([sys.executable,Path(__file__).parent/test],cwd=ROOT,check=True)
    cfg = a.read(a.CONFIG)
    reject(a.policy,dict(cfg,simulation={'enabled':True}))
    d = a.data()
    rows = d['equations']
    energy,radius = 'PHY.SR.ENERGY.001','PHY.GR.RADIUS.001'
    for change in ({'powers':{'E0':1,'m':-1}}, {'powers':{'m':'1+1'}},
                   {'parents':[energy]}, {'source':''}, {'ratio':[0,1]}):
        bad = deepcopy(d)
        bad['equations'][energy].update(change)
        reject(a.validate,bad)
    assert a.describe(d,'P001/F09')['mode']=='display only'
    for key in ('c','G','hbar','alpha','k_B'):
        assert a.report(d,key)==(ROOT/f'atlas/parameter-{key}.md').read_text()
    assert len(a.routes(d,'c'))==7
    assert a.routes(d,'c')==a.routes(d,'c')
    reject(a.routes,d,'__import__("os")')
    groups = a.grouped(d)
    assert len(groups)==1 and len(groups[0])==2
    assert {x['canonical'] for x in groups[0]}=={'E0 = FP*rs/2'}
    assert a.eliminate(rows,energy,radius,'m')['powers']=={'E0':1,'rs':-1,'G':1,'c':-4}
    reject(a.eliminate,rows,energy,radius,'p')
    steps = a.read('derivations/steps.json')
    first,last = 'DER.MASS.001','DER.MASS.002'
    for fields in ({'guard':''},{'inputs':[last,energy]},{'inputs':['MISSING',energy]},
                   {'inputs':[energy]},{'operation':'OP99'}):
        bad = deepcopy(steps)
        bad[first].update(fields)
        reject(a.replay,d,bad)
    hypo = deepcopy(d)
    hypo['equations'][energy]['kind']='hypothesis'
    assert a.replay(hypo,steps)['equations'][last]['kind']=='hypothesis'
    assert a.describe(a.data(True),last)['solutions']['E0']=='FP*rs/2'
    traced = a.clock()
    assert [r['id'] for r in traced['steps']]==[f'CLK{i:02}' for i in range(1,6)]
    for changes in ({'hypothetical':False},{'conditions':[]},{'parents':['CLK05']},{'residuals':{}}):
        broken = deepcopy(traced['steps'])
        broken[2].update(changes)
        reject(a.guard_trace,broken,traced['inputs'])
    inputs = deepcopy(traced['inputs'])
    inputs['TM.R']['status']='unavailable'
    reject(a.guard_trace,traced['steps'],inputs)
    packet = a.feedback(a.data(True),'SEED-G',last)
    assert packet['delivery']=='local draft' and not packet['scientific_acceptance']
    reject(a.feedback,d,'unknown',energy)
    submission = a.read('experiments/B05/submission.json')
    assert not a.review(submission,cfg)['publication_authorized']
    for changes in ({'claim':'discovery'},{'claim':'novelty candidate'},{'derivation':''}):
        reject(a.review,dict(submission,**changes),cfg)
    print('PASS policy, dimensions, parameter atlas, factor search, replay, premise inheritance and review gate')


if __name__=='__main__':
    main()
