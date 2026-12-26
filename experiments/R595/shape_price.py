"""Project common amplitude and bias out of the signed five-level shape box."""
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
from itertools import combinations

GRID = [F(i, 2) for i in range(6,11)]
LEVELS = [F(i,18) for i in (393,150,-38,-180,-277)]
INK = [(1120-F(s,n))/9 for s,n in [(70201,76),(95095,91),(103649,91),(31523,26),(110715,88)]]


def num(x):
    return D(x.numerator)/D(x.denominator)


def kernel(x, rate):
    distance = num(x)
    return (1+rate*distance)*(-rate*distance).exp()/distance**2


def drops(rate):
    return kernel(GRID[0],rate)-kernel(GRID[-1],rate)


def selection(rate, support):
    nominal = drops(rate)
    lo = [kernel(r+support,rate)/nominal for r in GRID]
    hi = [kernel(r-support,rate)/nominal for r in GRID]
    result = {}
    for i,j in combinations(range(len(GRID)),2):
        result[i+1,j+1] = (hi[i]-lo[j],lo[i]-hi[j])
    return result


def bound(labels, support, level_error, rate=1):
    """Raw interval before the monotone-reader gate.

    Raises ValueError if two positive drops give an empty gain interval.
    """
    readings = list(map(num,labels))
    up, down = map(lambda p: selection(p,support), (0,rate))
    observed = {(i,j): readings[i-1]-readings[j-1] for i,j in up}
    lower = D('-Infinity')
    upper = D('Infinity')
    active = [None, None]
    for ij, delta in observed.items():
        for kl, other in observed.items():
            def slack(law):
                return (other+2*level_error)*law[ij][0]-(delta-2*level_error)*law[kl][1]
            constant = slack(up)
            slope = slack(down)-constant
            if slope == 0:
                if constant < 0:
                    raise ValueError('incompatible constant row')
                continue
            edge = -constant/slope
            if slope > 0 and edge > lower:
                lower = edge
                active[0] = (ij,kl)
            elif slope < 0 and edge < upper:
                upper = edge
                active[1] = (ij,kl)
    if lower > upper:
        raise ValueError('no common gain and intercept')
    return lower, upper, active


def recover(labels, support, error, fraction, rate=1):
    """Construct an admissible amplitude and intercept after the domain check."""
    def value(r):
        return ((1-fraction)*kernel(r,0)/drops(0)
                +fraction*kernel(r,rate)/drops(rate))
    data = list(map(num,labels))
    hi = [value(r-support) for r in GRID]
    lo = [value(r+support) for r in GRID]
    pairs = list(combinations(range(len(data)),2))
    assert all(lo[i] > hi[j] for i,j in pairs)
    gain_min = max((data[i]-data[j]-2*error)/(hi[i]-lo[j]) for i,j in pairs)
    gain_max = min((data[i]-data[j]+2*error)/(lo[i]-hi[j]) for i,j in pairs)
    tol = D(10)**(-35)
    assert gain_max > 0 and gain_min <= gain_max+tol
    gain = (max(gain_min,0)+gain_max)/2
    bias = max(y-error-gain*u for y,u in zip(data,hi))
    assert max(gain*l+bias-y for l,y in zip(lo,data)) <= error+tol
    return gain,bias


if __name__ == '__main__':
    with localcontext() as ctx:
        ctx.prec=55
        for source, readings in [('box',LEVELS),('ink',INK)]:
            for radius in (0,50,60,61):
                support=F(radius,1000)
                low,high,rows=bound(readings,support,D(2))
                print(source,radius,round(low,9),round(high,9),rows,
                      tuple(round(n,6) for n in recover(readings,support,D(2),high)))
