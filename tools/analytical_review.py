"""Checked analytical extensions. This module has no publication transport."""
from copy import deepcopy
from graphlib import TopologicalSorter
from relations import eliminate, validate


def replay(registry, steps):
    data = deepcopy(registry)
    rows = data['equations']
    if rows.keys() & steps.keys():
        raise ValueError('reused identifier')
    for key in TopologicalSorter({k:r['inputs'] for k,r in steps.items()}).static_order():
        if key in rows:
            continue
        if key not in steps:
            raise ValueError('missing source '+key)
        step = steps[key]
        if (step['operation']!='OP03' or len(step['inputs'])!=2 or
                step['guard']!='positive' or not step['bridge'].strip()):
            raise ValueError('unsupported or unguarded derivation')
        hit = eliminate(rows,*step['inputs'],step['variable'])
        if not hit['powers']:
            raise ValueError('archive equivalent rows separately')
        rows[key] = dict(name=step['name'],powers=hit['powers'],ratio=hit['ratio'],
                         source='derivations/steps.json#'+key,
                         kind='hypothesis' if hit['hypothetical'] else 'derived',
                         domain=[step['bridge'],'positive variables only'],parents=hit['parents'],
                         experimental='no evidence upgrade',operation=step['operation'],
                         certificate=hit['multipliers'],eliminated=step['variable'])
    validate(data)
    return data


def review(packet, config):
    """Check completeness of a local submission. Never infer scientific acceptance."""
    for name in config['publication']:
        field = name.removeprefix('require_')
        if not isinstance(packet.get(field),str) or not packet[field].strip():
            raise ValueError('missing review field '+field)
    if packet.get('claim') not in ('known','conditional','novelty candidate'):
        raise ValueError('unverified discovery claim or missing claim type')
    if packet['claim']=='novelty candidate':
        for name in ('literature_review','independent_review'):
            if not isinstance(packet.get(name),str) or not packet[name].strip():
                raise ValueError('missing review field '+name)
    return dict(status='ready for human review',scientific_acceptance=False,
                publication_authorized=False)
