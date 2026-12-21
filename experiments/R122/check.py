"""Finite controls for the exact gamma slice. See proof.md for the theorem."""
from mpmath import mp

mp.dps = 90
one = mp.mpf(1)
m, q, G, C = one/2, one/3, 2*one, one/4
tol = mp.mpf('1e-60')


def h(u):
    return mp.sqrt((1-u)*(1+u))


def gamma(u):
    return 1/h(u)


def avg(law, f):
    return mp.fsum(p*f(x) for x, p in law)


def record(law):
    return [avg(law, lambda x: x**i) for i in range(3)] + [avg(law, gamma)]


def scale(law, a):
    return [(x, a*p) for x, p in law]


def pair(a, b, y):
    x = (a*y-b)/(y-a)
    w = (a-x)/(y-x)
    return [(x, 1-w), (y, w)]


def compensate(a, b, g):
    if not a*a < b < a:
        raise ValueError('outside interior')
    low = [(0*one, 1-a*a/b), (b/a, a*a/b)]
    base = avg(low, gamma)
    if g < base:
        raise ValueError('infeasible')
    if g == base:
        return low
    y = b/a
    for _ in range(200):
        y = (y+1)/2
        high = pair(a, b, y)
        top = avg(high, gamma)
        if top >= g:
            t = (g-base)/(top-base)
            return scale(low, 1-t) + scale(high, t)
    raise ArithmeticError('precision or search limit')


def stencil(d):
    u = [1-j*d for j in range(1, 6)]
    a, b = [1,-3,3,-1,0], [0,1,-3,3,-1]
    r = avg(list(zip(u, a)), gamma)/avg(list(zip(u, b)), gamma)
    assert r > 0
    signed = [(x, (i-r*j)/(4*(1+r))) for x,i,j in zip(u,a,b)]
    return [[(x, sign*p) for x,p in signed if sign*p > 0] for sign in (1,-1)]


def peak(diff):
    # On a knot cell the derivative is -2 sum p |x-t|, affine in t.
    knots = sorted({one*0, one} | {x for x,p in diff})
    test = knots.copy()
    for lo, hi in zip(knots, knots[1:]):
        left, right = [avg(diff, lambda x: abs(x-t)) for t in (lo, hi)]
        if left*right < 0:
            test.append(lo+(hi-lo)*left/(left-right))
    return max(abs(avg(diff, lambda x: (x-t)*abs(x-t))) for t in test)


def trial(d):
    arms = stencil(d)
    alpha = C*mp.sqrt(d)
    a,b,g = [(target-alpha*value)/(1-alpha)
             for target,value in zip((m,q,G),record(arms[0])[1:])]
    common = scale(compensate(a,b,g), 1-alpha)
    laws = [common+scale(law,alpha) for law in arms]
    for law in laws:
        assert all(0 <= x < 1 and p >= 0 for x,p in law)
    error = max(abs(x-y) for law in laws for x,y in zip(record(law),[1,m,q,G]))
    assert error < tol
    diff = laws[0]+scale(laws[1],-1)
    delta, gap = peak(diff), abs(avg(diff,h))
    assert 0 < delta <= 32*alpha*d*d and 0 < gap <= G**(one*3/5)*delta**(one*2/5)
    assert abs(avg(diff,lambda x: (x-(1-5*d))*abs(x-(1-5*d)))) < tol
    cap = max(x for x,p in diff)
    assert gap <= (gamma(cap)**3-1)*delta/4
    assert peak(laws[0]+scale(laws[0],-1)) < tol
    return delta, gap, error


def main():
    low = 1+m*m/q*(gamma(q/m)-1)
    assert len(compensate(m,q,low)) == 2
    for a,b,g in [(m,q,low-one/100),(m,m*m,G),(m,m,G)]:
        try:
            compensate(a,b,g)
        except ValueError:
            continue
        raise AssertionError('invalid record')
    print('d delta gap gap/d delta/d^2.5 record_error')
    for k in (4,6,8,12,16,24,32,48):
        d = one/2**k
        delta,gap,err = trial(d)
        print(*(mp.nstr(x,11) for x in (d,delta,gap,gap/d,delta/d**mp.mpf('2.5'),err)))


if __name__ == '__main__':
    main()
