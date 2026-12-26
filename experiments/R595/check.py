"""Session 77 · conditional shape prices, transfer response and calibration."""
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
from itertools import combinations
from functools import lru_cache
from pathlib import Path
import re
from sympy import Matrix, Rational as R, cosh, sinh, diff, symbols, expand, exp, simplify, sqrt, chebyshevt
from shape_price import kernel, GRID, LEVELS, INK, recover, bound, drops, num

root=Path(__file__).resolve().parent


@lru_cache(None)
def certified_kernel(t, law):
    if law == 0:
        return (1/t**2,)*2
    # Alternating remainder by Taylor's theorem at a positive argument.
    elt = total = F(1)
    for k in range(1,62):
        elt *= -t/k
        total += elt
    unit = (1+t)/t**2
    return total*unit, (total-elt)*unit


def certified_rows(support, law):
    def value(x):
        lo,hi = certified_kernel(x,law)
        a,b = certified_kernel(F(3),law)
        c,d = certified_kernel(F(5),law)
        return lo/(b-c),hi/(a-d)
    result = {}
    for i,j in combinations(range(5),2):
        u,v = value(GRID[i]-support),value(GRID[j]+support)
        l,m = value(GRID[i]+support),value(GRID[j]-support)
        result[i,j]=[(u[0]-v[1],l[0]-m[1]),(u[1]-v[0],l[1]-m[0])]
    return result


def certify(data, d, ink=False, error=F(2)):
    lower, upper, _ = bound(data,d,num(error))
    tolerance = F(1,10**11)
    assert F('-1.69') < F(lower) < 0 < F(upper)
    constraints = []
    laws = [certified_rows(d,p) for p in (0,1)]
    for i,j in laws[0]:
        for k,l in laws[0]:
            def endpoints(law):
                return [(data[k]-data[l]+2*error)*law[i,j][b][0]
                        -(data[i]-data[j]-2*error)*law[k,l][1-b][1] for b in (0,1)]
            constraints.append(tuple(map(endpoints,laws)))
    def margins(w):
        for a,b in constraints:
            yield ((1-w)*a[int(w>1)] + w*b[int(w<0)],
                   (1-w)*a[int(w<=1)] + w*b[int(w>=0)])
    for point in (lower,upper):
        direction = 1 if point<0 else -1
        inside = F(point)+direction*tolerance
        outside = F(point)-direction*tolerance
        assert min(row[0] for row in margins(inside)) >= 0
        assert min(row[1] for row in margins(outside)) < 0
        if error == 2:
            recover(data,d,D(2),point)
    return lower,upper


def interval():
    with localcontext() as ctx:
        ctx.prec=55
        for data in (LEVELS,INK):
            for d in (0,50,60,61):
                lo, hi = certify(data,F(d,1000))
                assert (hi >= 1)==(d>=61 or (data==INK and d==60))
                print('CERT', 'ink' if data==INK else 'row', d,round(lo,9),round(hi,9))
        x = D('2.939')
        y = D('5.061')
        scale=drops(0)/drops(1)
        assert 1-D('1.69')*(scale*(-x).exp()*(1+x+x*x/2)-1)>0
        assert 1+D('1.02')*(scale*(-y).exp()*(1+y)-1)>0
        assert certify(LEVELS,F('.05'),error=F(2)+F(1,18))[1] < D('.953')
        assert bound(LEVELS,F('.05'),num(F(2)+F(5,9)))[1] > 1
        print('PASS 100 affine conditions, 1e-11 rational brackets and signed reader gate')


def signed():
    x=[(R(r.numerator,r.denominator)-R(21,5))/R(8,5) for r in GRID]
    cols = [Matrix([chebyshevt(n,t) for t in x]) for n in (0,3,4,5)]
    u = Matrix([R(1,1)/r**2 for r in [(21+8*t)/5 for t in x]])
    v = Matrix([(1+r)*exp(-r)/r**2 for r in [(21+8*t)/5 for t in x]])
    w = Matrix([93733, -175552, 196808, -147392, 32403])/32403
    assert all(w.dot(col)==0 for col in cols)
    L = w.dot(u)/w.dot(v)
    assert abs(L.evalf(38)-R('2.79030905')) < R('1e-8')
    block = Matrix.hstack(*cols)
    levels = (L*v-u)
    solved = block[:4,:].inv()*levels[:4,:]
    assert simplify((block*solved-levels)[4])==0
    a, d = R(21,5), R(8,5)
    delta=sqrt(a*a-d*d)
    for n,goal in zip([3,4,5],['2.067789471','-.723891968','6.977620843']):
        h=2*(-d/(a+delta))**n*(a+n*delta)/delta**3
        assert abs((solved[n-2]/h).evalf(40) - R(goal)) < R('1e-8')
    shifted = R('562.5')*(u+block*Matrix([0,*list(solved[1:])])/100)
    errors = shifted-Matrix([R(val.numerator,val.denominator) for val in LEVELS])
    assert max(abs((val-39).evalf(39)) for val in errors) < R('1.74864')
    print('PASS signed third through fifth responses, exact fifth level and all five error budgets')


def transfer():
    q,h,t = symbols('q h t',positive=True)
    F=exp(-q*t)/t
    y=(F.subs(t,1-h)-F.subs(t,1+h))*(1-h*h)/(2*h)
    g=-F.diff(t).subs(t,1)
    H=(cosh(q*h)+sinh(q*h)/h)/(1+q)
    assert simplify((y-H*g).rewrite(exp))==0
    gain=H.subs({q:4,h:R(1,4)}).evalf(34)
    assert abs(gain-R('1.24877708187809')) < R('1e-13')
    assert R('5.905e-31') < (gain-1)*R(8,15)*R('4e-13')/299792458**2 < R('5.906e-31')
    assert simplify((t*sinh(t).diff(t)-sinh(t)).diff(t)-t*sinh(t))==0
    ball = 3*(t*cosh(t)-sinh(t))/t**3
    assert abs(ball.subs(t,R('1.07')).evalf(40)-R('1.119272'))<R('.0000005')
    B=(1+3*q)*exp(-3*q)/9-(1+5*q)*exp(-5*q)/25
    assert simplify(B.diff(q)-q*(exp(-5*q)-exp(-3*q)))==0
    print('PASS solar slope transfer, held reader scale, spherical charge and range derivative')


def common_gate():
    with localcontext() as ctx:
        ctx.prec=55
        U=D(63)/71
        weights=(1,-1-U,U)
        def shifted(rate):
            return [kernel(t+F('.05'),rate) for t in GRID]
        def contrast(values):
            return sum(c*y for c,y in zip(weights,(values[0],values[1],values[4])))
        v0,v1=shifted(0),shifted(1)
        M0,M1=map(contrast,(v0,v1))
        assert M0 < 0 < M1
        limit=-M0/M1
        assert abs(limit-D('3.1177782879')) < D('1e-10')
        ratio=drops(0)/drops(1)
        assert abs(limit/(ratio+limit)-D('.4734781592')) < D('1e-10')
        data=list(map(num,LEVELS))
        z=[a+limit*b for a,b in zip(v0,v1)]
        gain=(data[0]-data[-1])/(z[0]-z[-1])
        bias=data[0]+2-gain*z[0]
        assert max(abs(gain*row+bias-y) for row,y in zip(z,data)) <= 2+D('1e-45')
        assert max(abs(520*k-D('34.5')-y) for k,y in zip(v0,data)) <= 2
        span=F('.227')
        W=[sum(abs(c)*(kernel(t-span,p)-kernel(t+span,p))
               for c,t in zip(weights,[GRID[0],GRID[1],GRID[4]])) for p in (0,1)]
        assert abs(M1/W[1]-D('.08422109137')) < D('1e-10')
        cost=(-M0+W[0]/100)/(M1-W[1]/100)
        assert abs(cost/(ratio+cost)-D('.53070189845')) < D('1e-10')
        print('PASS common gate, both five-level witnesses and one-percent leakage price')


def check_scope():
    for alias in ['D2-01','D9-01','D2-05','D9-04','P188']:
        text=(root/(alias+'.md')).read_text()
        assert re.findall(r'^\*\*L(\d+)\b',text,re.M)==list(map(str,range(11))),alias
        for link in re.findall(r'\]\(([^)#]+)',text):
            if not link.startswith(('https://','http://')):
                assert (root/link).is_file(),link
    print('PASS five dossiers, eleven scopes and local references')


if __name__ == '__main__':
    interval()
    signed()
    transfer()
    common_gate()
    check_scope()
