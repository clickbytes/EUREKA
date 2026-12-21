"""Exact positive monomial relations. JSON values never become executable text."""
from fractions import Fraction
from graphlib import TopologicalSorter
from itertools import combinations
from math import gcd
import re
import sympy as s


def validate(data):
    vs, rows = data['variables'], data['equations']
    if data['version'] != 1 or data['dimensions'] != ['kg','m','s','A']:
        raise ValueError('unsupported dimension basis')
    for key,(meaning,unit,dims) in vs.items():
        if not re.fullmatch('[a-zA-Z][a-zA-Z0-9_]*',key) or not meaning or not unit:
            raise ValueError('incomplete variable')
        if len(dims)!=4 or any(type(d) is not int for d in dims):
            raise ValueError('invalid dimensions')
    for key,row in rows.items():
        if not re.fullmatch('[A-Z][A-Z0-9.]+',key) or not row['source'] or not row['name']:
            raise ValueError('missing provenance')
        if row['kind'] not in {'model','law','identity','definition','hypothesis','derived'}:
            raise ValueError('missing premise status')
        if not row['experimental'] or not row['domain'] or not all(row['domain']):
            raise ValueError('missing scope')
        if set(row['parents'])-rows.keys():
            raise ValueError('missing parent')
        powers = row['powers']
        if not powers or set(powers)-vs.keys() or any(
                type(n) is not int or not 0<abs(n)<=32 for n in powers.values()):
            raise ValueError('invalid exponent or variable')
        if len(row['ratio'])!=2 or any(type(n) is not int or n<=0 for n in row['ratio']):
            raise ValueError('positive rational coefficient required')
        if any(sum(vs[k][2][i]*n for k,n in powers.items()) for i in range(4)):
            raise ValueError(f'dimension mismatch in {key}')
    tuple(TopologicalSorter({k:r['parents'] for k,r in rows.items()}).static_order())
    defs = data['definitions']
    graph = {}
    for symbol,key in defs.items():
        if key not in rows or symbol not in rows[key]['powers']:
            raise ValueError('definition does not contain its symbol')
        graph[symbol] = (set(rows[key]['powers'])-{symbol}) & defs.keys()
    tuple(TopologicalSorter(graph).static_order())


def ancestors(rows,keys):
    seen, todo = set(),list(keys)
    while todo:
        key = todo.pop()
        if key not in seen:
            seen.add(key)
            todo.extend(rows[key]['parents'])
    return sorted(seen)


def scope(rows,keys):
    tree = ancestors(rows,keys)
    return dict(parents=list(keys), closure=tree,
                assumptions=sorted({d for k in tree for d in rows[k]['domain']}),
                hypothetical=any(rows[k]['kind']=='hypothesis' for k in tree),
                experimental='no evidence upgrade',novelty='unassessed')


def product(powers):
    return s.prod((s.Symbol(k,positive=True)**n for k,n in sorted(powers.items())),start=s.Integer(1))


def solve(row,symbol):
    rest = dict(row['powers'])
    n = rest.pop(symbol)
    base = s.Rational(*row['ratio'])/product(rest)
    result = base**s.Rational(1,n)
    if s.simplify(result**n-base)!=0:
        raise ValueError('failed back-substitution')
    return result


def routes(data,symbol):
    rows,defs = data['equations'],data['definitions']
    if symbol not in data['variables']:
        raise ValueError('unknown parameter')
    result = []
    for key,row in rows.items():
        if symbol not in row['powers']:
            continue
        def dependence(sym):
            if sym==symbol:
                return [[sym]]
            if sym not in defs:
                return []
            return [[sym]+path for other in sorted(rows[defs[sym]]['powers'])
                    if other!=sym for path in dependence(other)]
        paths = [path for k in row['powers'] if k!=symbol for path in dependence(k)]
        answer = solve(row,symbol)
        result.append(dict(id=key,kind=row['kind'],expression=f'{symbol} = {answer}',
                           latex=s.latex(answer),source=row['source'],definition_paths=paths,
                           independence='definition reuse' if paths else 'requires independent inputs',
                           **scope(rows,[key])))
    return result


def eliminate(rows,left,right,symbol):
    if left==right or any(symbol not in rows[k]['powers'] for k in (left,right)):
        raise ValueError('two distinct relations sharing the eliminated variable required')
    a,b = (rows[k] for k in (left,right))
    x,y = a['powers'][symbol], b['powers'][symbol]
    common = gcd(x,y)
    i,j = abs(y)//common, -x*(1 if y>0 else -1)//common
    powers = {k:e for k in sorted(a['powers'].keys()|b['powers'].keys())
              if (e:=i*a['powers'].get(k,0)+j*b['powers'].get(k,0))}
    ratio = Fraction(*a['ratio'])**i*Fraction(*b['ratio'])**j
    if symbol in powers:
        raise ValueError('incomplete elimination')
    if not powers and ratio!=1:
        raise ValueError('inconsistent equations')
    return dict(powers=powers,ratio=[ratio.numerator,ratio.denominator],
                expression=f'{product(powers)} = {ratio}',operation='OP03',eliminated=symbol,
                multipliers=[i,j],level='L2' if not powers else 'L3',
                **scope(rows,[left,right]))


def connections(data):
    """Search one elimination deep and match proportional power vectors."""
    rows = data['equations']
    for left,right in combinations(rows,2):
        for v in sorted(rows[left]['powers'].keys() & rows[right]['powers'].keys()):
            out = eliminate(rows,left,right,v)
            # Match full monomial on one side of another solved relation.
            for other,row in rows.items():
                if other in (left,right):
                    continue
                for target in row['powers']:
                    if target in out['powers']:
                        continue
                    p = row['powers'][target]
                    common = {k:n for k,n in row['powers'].items() if k!=target}
                    if not common or not common.keys() <= out['powers'].keys():
                        continue
                    k = next(iter(common))
                    factor = Fraction(out['powers'][k],common[k])
                    if any(out['powers'][z]!=factor*n for z,n in common.items()):
                        continue
                    rest = {z:n for z,n in out['powers'].items() if z not in common}
                    if not rest:
                        continue
                    expr = s.Rational(*out['ratio'])*(s.Symbol(target,positive=True)**p /
                            s.Rational(*row['ratio']))**s.Rational(factor.numerator,factor.denominator)
                    if s.simplify(expr.subs(s.Symbol(target,positive=True),solve(row,target)) *
                                  product(common)**s.Rational(factor.numerator,factor.denominator)
                                  -s.Rational(*out['ratio']))!=0:
                        raise ValueError('factor substitution failed')
                    # A positive monomial can be canonicalized by solving
                    # for the same pivot in every algebraic arrangement.
                    residual = product(rest)/expr
                    pivot = min(residual.free_symbols, key=str)
                    n = residual.as_powers_dict()[pivot]
                    canonical = (pivot**n/residual)**(1/n)
                    yield dict(elimination=out,match=other,operation='OP14',
                               canonical=f'{pivot} = {s.simplify(canonical)}',
                               substitution=dict(target=target,power=p,common=common,
                                                 multiplier=str(factor),residual='0'),
                               review='Verify cross-domain variable identities before reuse.',
                               expression=f'{product(rest)} = {expr}',level='L4 candidate',
                               **scope(rows,[left,right,other]))


def grouped(data):
    """Retain different routes, folding equivalent scalar equations."""
    groups = {}
    for hit in connections(data):
        groups.setdefault(hit['canonical'],[]).append(hit)
    return list(groups.values())
