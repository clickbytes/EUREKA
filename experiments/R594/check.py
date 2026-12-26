"""R594 · exhaustive pair inequalities, exterior and exact response checks."""
from pathlib import Path
from itertools import combinations
import re
from sympy import Rational as R, diff, exp, simplify, symbols, expand, cosh, sinh, pi, I, log


X = [R(n, 2) for n in range(6,11)]
Y = [R(y, 18) for y in (393,150,-38,-180,-277)]
ROOT = Path(__file__).resolve().parent


def kernel(r, p):
    if p == 0:
        return 1/r**2
    return ((1+r*p)*exp(-r*p)/r**2).evalf(45)


def price(x, y, d, p):
    # This iterates over the finitely many inequalities defining the certificate.
    upper = [kernel(r-d,p) for r in x]
    lower = [kernel(r+d,p) for r in x]
    pairs = list(combinations(range(len(x)),2))
    floor = 0
    for i,j in pairs:
        high = upper[i]-lower[j]
        for k,l in pairs:
            low = lower[k]-upper[l]
            assert high > 0 and low > 0
            floor = max(floor, ((y[i]-y[j])*low-(y[k]-y[l])*high)/(2*(high+low)))
    gain = max((y[i]-y[j]-2*floor)/(upper[i]-lower[j]) for i,j in pairs)
    intercept = max(a-floor-gain*b for a,b in zip(y, upper))
    assert gain > 0
    slack = min(a+floor-gain*b-intercept for a,b in zip(y,lower))
    assert slack > -R('1e-36')
    return floor, gain, intercept


def markers():
    assert price(X,Y,0,0) == (R(13619,14112),R(8375,16),-R(499019,14112))
    assert price(X,Y,R(42,1000),0)[0] > 0 == price(X,Y,R(43,1000),0)[0]
    for microns, expected in [(0,'3.262807'),(20,'2.693125'),(42,'2.293883'),
                               (43,'2.278258'),(50,'2.167674'),(60,'2.005950'),(61,'1.989531')]:
        e, gain, offset = price(X,Y,R(microns,1000),1)
        assert abs(e-R(expected)) < R('.00000055'), (microns,e)
        if not microns or microns >= 50:
            for alternative in (-R(95,9),-R(85,9)):
                assert abs(price(X,Y[:3]+[alternative,Y[4]],R(microns,1000),1)[0]-e) < R('1e-35')
    centers = [(R(5451,10)/(y+R('36.9')))**R(1,2) for y in Y]
    assert all(abs(t-label) <= R(1,20) for t,label in zip(centers,X))
    assert price(X,Y[:3]+[-R(95,9),Y[4]],R('.043'),0)[0] > 0
    ink = [(1120-R(a,b))/9 for a,b in [(70201,76),(95095,91),(103649,91),(31523,26),(110715,88)]]
    assert price(X,ink,R('.06'),1)[0] < 2 < price(X,Y,R('.06'),1)[0]
    assert price(X,ink,R('.05'),1)[0] > 2
    print('PASS 100 linked inequalities per profile, feasible gain, five centers and masked-marker endpoints')


def placement():
    x, p = symbols('x p',positive=True)
    f = (1+p*x)*exp(-p*x)/x**2
    g = -diff(f,x)
    v = p*x
    den = v**2+2*v+2
    assert simplify(x**2*diff(log(g),x,2)-3+2*v**3*(v+2)/den**2)==0
    assert simplify(-diff(log(g),x)-p-(v**2+4*v+6)/(x*den))==0
    q0 = (2*x+1)*(x+2)**2/(x**2*(2*x+3))
    assert simplify(q0.diff(x)+12*(x+1)**2*(x+2)/(x**3*(2*x+3)**2))==0
    assert q0.subs(x,R('4.16907')) > R(431,239) > q0.subs(x,R('4.16908'))
    def Q(t):
        a,b,c = [kernel(t+i,1) for i in range(3)]
        return (a-b)/(b-c)
    assert Q(10) > R(503,167) > Q(11)
    assert R(431,239) < exp(1)
    print('PASS shift monotonicity, log gradient and two shared-origin brackets')


def geometry():
    x, p = symbols('x p',positive=True)
    t = p*x
    kernel2 = (1+p*x)*exp(-t)/x**2
    assert simplify(x**4*exp(t)*kernel2.diff(x,2) - (t**3+3*t**2+6*t+6))==0
    assert simplify((x*cosh(x)-sinh(x)).diff(x)-x*sinh(x))==0
    assert simplify(3*(x*cosh(x)-sinh(x)).series(x,0,6).removeO()/x**3-1-x*x/10)==0
    assert simplify((1/(1-x)**2+1/(1+x)**2)/2-(1+x**2)/(1-x**2)**2)==0
    for width, allowed in [(176,False),(177,True)]:
        d=R(width,1000)
        mid=(kernel(R('3.95')-d,1)+kernel(R('3.95')+d,1))/2
        q=(kernel(R('3.05'),1)-mid)/(mid-kernel(R('5.05'),1))
        assert bool(q <= R(503,167)) is allowed
    ell = R(177,1000)
    def common(delta):
        return [(kernel(r+delta,1)+kernel(r-delta,1))/2 for r in X[::2]]
    def quotient(vals):
        a,b,c = vals
        return (a-b)/(b-c)
    assert quotient(common(ell)) > quotient(common(0)) > R(503,167)
    assert quotient([kernel(r+ell+R('.05'),1) for r in X[::2]]) > R(503,167)
    print('PASS sphere response, axial witness and support with known first moment')


def response():
    eps = symbols('eps', real=True)
    taps = [1-eps/4, 3*eps/16, -eps/8, eps/16]
    for harmonic, gain in enumerate([1,1,1-eps,1]):
        row = taps[0]+sum(taps[j]*(I**(harmonic*j)+(-I)**(harmonic*j)) for j in range(1,4))
        assert expand(row-gain)==0
    def shape(p):
        a,b,c = (kernel(R(r),p) for r in (3,4,5))
        return (a-2*b+c)/(a-c)
    assert shape(0)==R(47,128)
    assert abs(shape(1)-R('.599567621924')) < R('1e-12')
    assert abs(10*(shape(1)-shape(0))-R('2.3238012')) < R('1e-7')
    w=[81,-256,175]
    assert sum(w)==0 and sum(R(i,r**2) for i,r in zip(w,[3,4,5]))==0
    assert sum(i*v for i,v in zip(w,Y[::2]))/256 == -R(3457,2304)
    print('PASS signed filter, curvature cost, subtraction null and three-marker projection')


def scope():
    for alias in ['D1-01','D2-01','D2-05','D9-01','D9-04']:
        data=(ROOT/(alias+'.md')).read_text()
        assert re.findall(r'^\*\*L(\d+)\b',data,re.M)==list(map(str,range(11))),alias
        for link in re.findall(r'\]\(([^)#]+)',data):
            if not link.startswith(('https://','http://')):
                assert (ROOT/link).is_file(),link
    print('PASS five dossiers, eleven scopes and local references')


if __name__ == '__main__':
    markers()
    placement()
    geometry()
    response()
    scope()
