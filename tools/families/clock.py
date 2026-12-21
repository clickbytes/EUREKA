"""Known proper-time controls, including partial certificates from R122."""
import sympy as s

u, B, D, G, r, C = s.symbols('u B D G r C', positive=True)
m, q, y, x = s.symbols('m q y x', positive=True)


def h(v):
    return s.sqrt(1-v**2)


def dimensions():
    # Dimension monomials, not measured values. L=length and T=time.
    L, T = s.symbols('L T', positive=True)
    speed = L/T
    moving = L/speed
    return s.Tuple(speed, moving, T), {
        'speed ratio dimension': speed/(L/T)-1,
        'moving contribution minus stop dimension': moving-T,
    }


def integrate():
    # Uniform speed law on [0,B] from u(t)=Bt/T.
    value = (B*h(B)+s.asin(B))/(2*B)
    return value, {
        'primitive derivative': s.diff(B*value, B)-h(B),
        'zero primitive': s.limit(B*value, B, 0, dir='+'),
        'rest limit': s.limit(value, B, 0, dir='+')-1,
    }


def equal_mean():
    a, b = s.Rational(1,10), s.Rational(9,10)
    mean = s.Rational(1,2)
    gap = h(mean)-(h(a)+h(b))/2
    return gap, {'matched mean': (a+b)/2-mean,
                 'gap': gap-(10*s.sqrt(3)-s.sqrt(99)-s.sqrt(19))/20}


def endpoint():
    gap = h(1-u)
    scaled = s.limit(gap/s.sqrt(u), u, 0, dir='+')
    return scaled, {'square': gap**2-u*(2-u), 'positive limit': scaled-s.sqrt(2)}


def cap_series():
    factor = (h(B)**(-3)-1)/4
    poly = s.series(factor,B,0,6).removeO()
    return poly, {'quadratic': poly.coeff(B,2)-s.Rational(3,8),
                  'quartic': poly.coeff(B,4)-s.Rational(15,32),
                  'remainder': s.limit((factor-poly)/B**4,B,0)}


def propagate():
    smoothing = (D/G)**s.Rational(2,5)
    bias = G*smoothing/2
    scan = D/(2*smoothing**s.Rational(3,2))
    return bias+scan, {'balanced terms': bias-scan,
                       'bound': bias+scan-G**s.Rational(3,5)*D**s.Rational(2,5)}


def eliminate():
    lower = (m*y-q)/(y-m)
    weight = (m-lower)/(y-lower)
    return s.Tuple(lower, weight), {
        'mean': weight*y+(1-weight)*lower-m,
        'second moment': weight*y**2+(1-weight)*lower**2-q,
        'contact': lower.subs(y,q/m),
    }


def remove():
    g = s.symbols('g1:6', positive=True)
    a, b = (1,-3,3,-1,0), (0,1,-3,3,-1)
    dot = lambda left, right: sum(i*j for i,j in zip(left,right))
    ratio = dot(a,g)/dot(b,g)
    weights = s.Tuple(*[(i-ratio*j)/(4*(1+ratio)) for i,j in zip(a,b)])
    checks = {f'order {k}': dot(weights,[i**k for i in range(1,6)]) for k in range(3)}
    checks.update(gamma=dot(weights,g), positive_mass=sum(weights[::2])-1)
    return weights, checks


def bound():
    alpha = C*s.sqrt(u)
    at_knot = 2*alpha*u**2/(4*(1+r))
    envelope = 2*alpha*(4*u)**2
    return s.Tuple(at_knot,envelope), {
        'first knot': at_knot-C*u**s.Rational(5,2)/(2*(1+r)),
        'envelope': envelope-32*C*u**s.Rational(5,2),
    }


def rate():
    d = (D/(32*C))**s.Rational(2,5)
    return d, {'scan allowance': 32*C*d**s.Rational(5,2)-D,
               'log slope': D*s.diff(d,D)/d-s.Rational(2,5)}


def recipe(fn, primary, other, operation, domain, fixed, claim, limits,
           units='Dimensionless', boundary='Single lab time law, no acceleration constraint'):
    return dict(key='clock.'+fn.__name__, inputs=[primary,other], operation=operation,
                units=units, domain=domain, fixed=fixed, claim=claim, limits=limits,
                boundary=boundary, compute=fn)


RECIPES = [
    recipe(dimensions,'P017/F01','P017/F04','dimensions','Moving legs with 0<v<c',
           'One lab, c', 'Path length divided by speed has the dimension of stop time.',
           'L and T denote dimensions. Integrate stops in time separately.', 'm, s, m/s'),
    recipe(integrate,'P017/F04','P017/F01','integrate','0<B<1, u=Bt/T',
           'Trip duration T, peak speed B in c units', 'Return the normalized proper time of a uniform speed law.',
           'A single ramp, without speed reversals.'),
    recipe(equal_mean,'P017/F02','P017/F04','break','u=1/2 or equal times at 1/10 and 9/10',
           'Mean speed 1/2, duration T', 'Constant speed gives greater proper time at identical distance.',
           'One exact pair. The strict sign follows by concavity.'),
    recipe(endpoint,'P062/F02','P017/F04','limit','u here is the positive distance below speed one',
           'Null endpoint as a limiting comparator', 'Scaled target contrast tends to sqrt(2).',
           'No massive trajectory at speed one.'),
    recipe(cap_series,'P074/F01','P062/F02','expand','B near zero from above',
           'Common exact first two speed moments, cap B',
           'Quadratic and quartic terms of the cap bound coefficient.',
           'Local expansion only. The exact coefficient diverges near one.'),
    recipe(propagate,'P074/F03','P074/F01','propagate','0<D<=1, G>=1',
           'Scan sup distance allowance D and common gamma ceiling G',
           'Balance smoothing bias and propagated scan error under a budget.',
           'This uses the smoothed kernel estimate, without assuming a fixed cap or optimizing the constant.'),
    recipe(eliminate,'P075/F01','P074/F04','eliminate','m²<q<m, q/m<=y<1',
           'Mean m, second moment q and upper speed y',
           'Eliminate the lower speed and upper probability.',
           'Choosing y to meet a prescribed mean gamma needs an additional scalar equation.'),
    recipe(remove,'P075/F02','P075/F01','remove','g_j=gamma(1-jd), 0<d<1/5',
           'Five equidistant speeds', 'Cancel the exact gamma difference as well as three polynomial moments.',
           'Requires two positive third differences. Target survival is proved separately.'),
    recipe(bound,'P075/F04','P075/F02','bound','u denotes spacing d, 0<d<1/5, r>0, 0<C<G-G*',
           'Matched compensated triple and sufficiently small spacing',
           'First internal knot contrast and uniform scan envelope.',
           'Uses polynomial cancellation and common compensation from R122.'),
    recipe(rate,'P075/F05','P075/F04','map','Small positive scan allowance D, 0<C<G-G*',
           'Exact interior triple with gamma slack',
           'Recover the spacing and exponent from the envelope.',
           'Exponent only. The clock contrast and upper bound require P075/F03 and P074/F03.'),
]
