"""Exact identifiability on consistent positive monomial systems in fixed SI units."""
import sympy as s
from relations import scope


def primitive(vector):
    denominator = s.ilcm(1,*(v.q for v in vector))
    integers = [int(denominator*v) for v in vector]
    return [n//int(s.igcd(0,*integers)) for n in integers]


def matrix(symbols,rows,keys,known):
    vectors = [[rows[k]['powers'].get(v,0) for v in symbols] for k in keys]
    vectors.extend([[int(v==k) for v in symbols] for k in known])
    return s.Matrix(vectors) if vectors else s.zeros(0,len(symbols))


def infer(registry,target,known,keys,removals=True):
    symbols = sorted(registry['variables'])
    rows = registry['equations']
    if (target not in symbols or target in known or set(known)-set(symbols)
            or len(known)!=len(set(known)) or not keys or len(keys)!=len(set(keys))
            or set(keys)-rows.keys()):
        raise ValueError('distinct known variables, separate target and valid equations required')
    laws = matrix(symbols,rows,keys,[])
    constants = [s.Rational(*rows[k]['ratio']) for k in keys]
    for dependence in laws.T.nullspace():
        if s.prod(q**e for q,e in zip(constants,primitive(dependence)))!=1:
            raise ValueError('inconsistent positive relations')
    A = matrix(symbols,rows,keys,known)
    i = symbols.index(target)
    result = dict(target=target,known=known,scope=scope(rows,keys),
                  condition='All readings compatible, all variables positive in fixed SI units. '
                            'Only the listed equalities constrain the model. Hold constants explicitly.')
    free = next((v for v in A.nullspace() if v[i]),None)
    if free is not None:
        direction = s.Matrix(primitive(free))
        if A*direction!=s.zeros(A.rows,1) or not direction[i]:
            raise ValueError('invalid symmetry')
        result.update(identified=False,operation='OP16',
                      witness='From any solution x, take x_j times t^d_j for t>0, t!=1.',
                      exponents={v:int(d) for v,d in zip(symbols,direction) if d})
    else:
        target_row = s.eye(len(symbols))[:,i]
        coeff,params = A.T.gauss_jordan_solve(target_row)
        coeff = coeff.subs({v:0 for v in params})
        if A.T*coeff!=target_row:
            raise ValueError('invalid reconstruction')
        inputs = constants+[s.Symbol(k,positive=True) for k in known]
        value = s.prod(q**e for q,e in zip(inputs,coeff))
        used = [k for k,e in zip(keys,coeff) if e]
        result.update(identified=True,operation='OP09',expression=str(value),
                      certificate={k:str(e) for k,e in zip(keys+known,coeff) if e},
                      derivation=scope(rows,used),
                      sensitivities={k:str(s.diff(value,s.Symbol(k,positive=True))) for k in known})
    if removals:
        result['identified_without'] = {
            k:infer(registry,target,known,[other for other in keys if other!=k],False)['identified']
            if len(keys)>1 else False for k in keys}
    return result
