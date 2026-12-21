"""Known controls in one family. No automatic translation or physical discovery."""
from pathlib import Path
import json
import subprocess
import sys

from benchmark import paired, run


def controls(selected):
    import sympy as s
    for paper in ('P018','P044','P070'):
        path = Path('papers') / paper / 'registry.json'
        if path.read_bytes() != subprocess.check_output(['git','show',f'1f878a0:{path}']):
            raise ValueError(f'Check changed {paper} input before proceeding')

    M, Q, U, k, w = s.symbols('M Q U lambda w', positive=True)
    q = s.Symbol('q', real=True)
    t = s.Symbol("t", nonnegative=True)
    b = t/(1+t)
    G = s.sqrt(1+w**2)
    beta = w/G
    F = lambda m, x: s.sqrt(m**2+x**2)
    H = lambda u,m,x: u-m+F(m,x)
    v = s.diff(H(U,M,q), q)  # v/c
    m1 = M+k*Q
    gap = H(U+Q,m1,q)-H(U,M,q)
    fixed_p = (1-k)*Q + k*Q*(M+m1)/(F(M,q)+F(m1,q))
    fixed_v = H(U+Q,m1,w*m1)-H(U,M,w*M)
    dq = w*(m1-M)
    phase = fixed_v-beta*dq

    def equal(left, right):
        if s.simplify(left-right) != 0:
            raise ValueError((left, right))

    def inverse(gain, speed):
        if not 0 < speed < 1:
            raise ValueError('Require positive subluminal speed')
        return gain*s.sqrt(1-speed**2)/speed

    def task(i):
        if i==1:
            equal(v,q/F(M,q))
            equal(s.diff(v,q).subs(q,0),1/M)
            return str(v)
        if i==2:
            equal(v.subs(q,w*M),beta)
            equal(s.diff(v,q),M**2/F(M,q)**3)
            return str(w*M)
        if i==3:
            equal(gap,fixed_p)
            equal(fixed_p.subs(k,1),Q*(2*M+Q)/(F(M+Q,q)+F(M,q)))
            equal(fixed_p.subs(k,1/(1+t))/Q,
                  b+(1-b)*(2*M+(1-b)*Q)/(F(M,q)+F(M+(1-b)*Q,q)))
            return str(fixed_p)
        if i==4:
            equal(fixed_v,Q*(1+k*(G-1)))
            equal(fixed_v.subs(k,1),Q*G)
            equal(dq,w*k*Q)
            return str(s.simplify(fixed_v))
        if i==5:
            equal(phase/Q,1+k*(1/G-1))
            equal((phase/Q).subs(k,1/(1+t)),b+(1-b)/G)
            equal(dq/w,k*Q)
            # M=10, U=8, Q=4, lambda=4/5, beta=3/5. Independent ledger.
            example = {M:10,U:8,Q:4,k:s.Rational(4,5),w:s.Rational(3,4)}
            equal(fixed_v.subs(example),s.Rational(24,5))
            equal(phase.subs(example),s.Rational(84,25))
            equal(inverse(s.Rational(12,5),s.Rational(3,5)),s.Rational(16,5))
            for invalid in [0,1]:
                try:
                    inverse(1,invalid)
                except ValueError:
                    continue
                raise AssertionError('Singular observation accepted')
            return str(1+k*(1/G-1))
        raise ValueError(i)
    return [task(int(i)) for i in selected]


if __name__ == '__main__':
    if sys.argv[1:]:
        print(json.dumps(controls(sys.argv[1:])))
    else:
        def compute(*indices):
            return json.loads(run(__file__, *indices))
        ids = list('12345')
        paired('five_energy_controls',lambda:[compute(i)[0] for i in ids],lambda:compute(*ids))
        print(json.dumps(compute(*ids)))
