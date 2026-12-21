"""Independent finite checks of the clock recipe outputs."""
from pathlib import Path
import sys
import math
import sympy as s
from mpmath import mp

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT/'tools'), str(ROOT/'experiments')]
from families import clock as c
from R122 import check as witness


def close(x,y):
    assert abs(float(x)-float(y)) < 1e-10, (x,y)


def main():
    speed, moving, stop = c.dimensions()[0]
    assert moving == stop and str(speed) == 'L/T'
    B = mp.mpf('0.8')
    close(c.integrate()[0].subs(c.B,B), mp.quad(lambda t:witness.h(B*t),[0,1]))
    close(c.equal_mean()[0]*s.Rational(36525,100),55.001806074258)
    close(c.endpoint()[0], witness.h(1-mp.mpf('1e-25'))/mp.sqrt(mp.mpf('1e-25')))
    for b in (0.001,0.99):
        remainder = (1/math.sqrt(1-b*b)**3-1)/4-float(c.cap_series()[0].subs(c.B,b))
        assert abs(remainder)<1e-10 if b<0.01 else remainder>10
    close(c.propagate()[0].subs({c.G:2,c.D:s.Rational(1,16)}),0.5)
    lower,p = c.eliminate()[0].subs({c.m:s.Rational(1,2),c.q:s.Rational(1,3),c.y:s.Rational(3,4)})
    assert lower == s.Rational(1,6) and p == s.Rational(4,7)
    weights = c.remove()[0]
    for k in (4,8,12):
        d = mp.mpf(2)**(-k)
        subs = {g:s.Float(str(witness.gamma(1-int(str(g)[1:])*d)),75) for g in weights.free_symbols}
        w = weights.subs(subs)
        expected = {x:p for arm,sign in zip(witness.stencil(d),(1,-1)) for x,p in arm for p in (sign*p,)}
        for j,value in enumerate(w,1):
            close(value,expected[1-j*d])
        peak,_,_ = witness.trial(d)
        ratio = w[-1]/w[0]
        lo,hi = c.bound()[0].subs({c.u:d,c.r:ratio,c.C:s.Rational(1,4)})
        assert float(lo)<float(peak)<float(hi)
        close(c.rate()[0].subs({c.D:hi,c.C:s.Rational(1,4)}),d)
    assert c.eliminate()[0][0].subs({c.m:1,c.q:2,c.y:1}).has(s.zoo)
    assert not c.integrate()[0].subs(c.B,2).is_real
    print('PASS clock dimensions, integral, contrast, limit, expansion, propagation and exact records')


if __name__ == '__main__':
    main()
