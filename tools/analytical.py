"""EUREKA analytical entry point. No simulation or executable registry inputs."""
import argparse
import json
from graphlib import TopologicalSorter
from pathlib import Path
import sys

from atlas import unique_object
from batch import catalog, closure
from relations import validate, grouped, eliminate, routes, solve, scope
from analytical_sources import discover, scan
from inference import infer
from analytical_review import replay, review

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT/'research-mode.json'


def read(path):
    return json.loads((ROOT/path).read_text(encoding='utf-8'),object_pairs_hook=unique_object)


def policy(cfg):
    if cfg['research_mode']!='analytical' or cfg['simulation']['enabled'] is not False:
        raise ValueError('analytical mode requires simulations disabled')
    for feature in ('symbolic_derivation','analytical_counterexamples','cross_project_research',
                    'historical_reconstruction','formal_verification'):
        if cfg[feature]['enabled'] is not True:
            raise ValueError('required analytical capability disabled')
    for field in ('derivation','assumptions','model_comparison','final_equations','dependency_graph'):
        if cfg['publication']['require_'+field] is not True:
            raise ValueError('weakened publication criteria')
    if (cfg['novelty']['allow_unverified_discovery_claims'] is not False or
            cfg['novelty']['require_literature_review'] is not True or
            cfg['experimental_data']['existing_measurements']!='allowed'):
        raise ValueError('invalid evidence policy')


def data(derived=False):
    policy(read(CONFIG))
    registry = read('formulas/registry.json')
    validate(registry)
    return replay(registry,read("derivations/steps.json")) if derived else registry


def guard_trace(trace,sources):
    ids = {x['id']:x for x in trace}
    if not ids or len(ids)!=len(trace) or ids.keys() & sources.keys():
        raise ValueError('duplicate or empty trace')
    graph = {k:v['parents'] for k,v in ids.items()}
    for key in TopologicalSorter(graph).static_order():
        if key in sources:
            if sources[key]['status']!='available':
                raise ValueError('unverified source '+key)
            continue
        if key not in ids:
            raise ValueError('unknown trace input '+key)
        item = ids[key]
        if (not item['conditions'] or not all(item['conditions']) or not item['parents']
                or not item['residuals'] or set(item['residuals'].values())!={'0'}
                or type(item['hypothetical']) is not bool):
            raise ValueError('incomplete derivation '+key)
        if any(ids[p]['hypothetical'] for p in item['parents'] if p in ids) and not item['hypothetical']:
            raise ValueError('lost hypothetical premise')
    return trace


def clock():
    from analytical_clock import trace
    sources = {x['id']:x for x in scan() if x['id'] in {'SEED.H','TM.R','STO.E'}}
    steps = guard_trace(trace(),sources)
    meta = read('formulas/clock.json')
    nodes = catalog()
    if any('expression' not in nodes.get(k,{}) for k in meta['related']):
        raise ValueError('unresolved clock comparison')
    return dict(meta,inputs=sources,steps=steps,review='author review pending')


def report(registry,parameter):
    notes = read("formulas/constant-routes.json")
    if parameter not in notes:
        return monomial_report(registry, parameter)
    title, discussion = notes[parameter]
    header = (monomial_report(registry, parameter) if parameter in registry["variables"]
              else f"# Parameter atlas · {parameter}\n")
    links = " · ".join(f"[{k}](parameter-{k}.md)" for k in notes)
    return (header + f"\n## {title}\n\n{discussion}\n\n{links}\n\n"
            "[Sources and scope](../FINDINGS/session-07-sources.md)\n")


def monomial_report(registry,parameter):
    rows = registry['equations']
    if parameter not in registry['variables']:
        raise ValueError('unknown parameter')
    meaning,unit,_ = registry['variables'][parameter]
    lines = [f'# Parameter atlas · {parameter}', '', f'{meaning} ({unit}). Positive branches only.',
             '', 'All routes in the curated monomial registry. Shared definitions can make an inverse circular. '
             'An unflagged route still requires an independent calibration and compatible system boundaries.', '']
    for r in routes(registry,parameter):
        lines.extend([f"## {r['id']} · {rows[r['id']]['name']}",'',
                      f"$\\displaystyle {parameter} = {r['latex']}$",'',
                      f"**{r['kind']}** · {r['independence']} · {r['source']}",'',
                      ', '.join(r['assumptions'])+'.',''])
        if r['definition_paths']:
            lines.extend(['Recorded definition reuse via '+' and '.join(' → '.join(p) for p in r['definition_paths'])+'.',''])
    return '\n'.join(lines).rstrip()+'\n'


def describe(registry,key):
    rows = registry['equations']
    if key in rows:
        row = rows[key]
        return dict(id=key,record=row,variables={k:registry['variables'][k] for k in row['powers']},
                    solutions={k:str(solve(row,k)) for k in row['powers']},lineage=scope(rows,[key]))
    if key.startswith('P') and '/' in key:
        nodes = catalog()
        if 'expression' not in nodes.get(key,{}):
            raise ValueError('unknown paper formula')
        return dict(id=key,record=nodes[key],lineage=closure(nodes,[key]),mode='display only')
    if key.startswith('CLK'):
        bundle = clock()
        by_id = {x['id']:x for x in bundle['steps']}
        return dict(record=by_id[key],context=bundle)
    return next(x for x in scan() if x['id']==key)


def feedback(registry,lab,key):
    pins = read('docs/pins.json')
    if lab not in pins:
        raise ValueError('unknown feedback destination')
    item = describe(registry,key)
    package = dict(destination=lab,pin=pins[lab],action='review only',formula=item,
                   question='Are definitions, branches, boundary and inherited assumptions compatible?',
                   delivery='local draft',scientific_acceptance=False)
    return package


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cli = parser.add_subparsers(dest='command',required=True)
    for name in ('clock','connect','program','sources'):
        cli.add_parser(name)
    for name,arg in (('atlas','parameter'),('show','key'),('discover','lab')):
        cli.add_parser(name).add_argument(arg)
    query = cli.add_parser("infer")
    query.add_argument("target")
    query.add_argument("--known",nargs="*",default=[])
    query.add_argument("--using",nargs="+",required=True)
    cli.add_parser('review').add_argument('packet',type=Path)
    pair = cli.add_parser('eliminate')
    for field in ('left','right','variable'):
        pair.add_argument(field)
    packet = cli.add_parser('feedback')
    packet.add_argument('lab')
    packet.add_argument('key')
    args = parser.parse_args()
    reg = data(derived=args.command in {'infer','show','feedback','eliminate'})
    if args.command=='atlas':
        print(report(reg,args.parameter),end='')
        return
    actions = {
        'review':lambda:review(read(args.packet),read(CONFIG)),
        'infer':lambda:infer(reg,args.target,args.known,args.using),
        'clock':clock,'connect':lambda:grouped(reg),'sources':scan,
        'program':lambda:read('integrations/campaigns.json'),
        'show':lambda:describe(reg,args.key),'discover':lambda:discover(args.lab),
        'eliminate':lambda:eliminate(reg['equations'],args.left,args.right,args.variable),
        'feedback':lambda:feedback(reg,args.lab,args.key),
    }
    print(json.dumps(actions[args.command](),indent=2,ensure_ascii=False,sort_keys=True))


if __name__=='__main__':
    try:
        main()
    except (ValueError, KeyError, StopIteration) as error:
        sys.exit(str(error) or 'unknown formula')
