"""Exact controls for R145. No fitting, simulation or eval of registry data."""
import sympy as s

if not __debug__:
    raise RuntimeError("Run without -O")

F = s.Rational


def zero(expr):
    residual = s.factor(expr)
    assert residual == 0, residual


def shape():
    U, k, rho, x, Q = s.symbols('U k rho x Q', positive=True)
    shift = s.symbols('shift', real=True)
    M = U / k
    kappa = rho / M
    lam = ((U + Q) / k - M) / Q
    zero(kappa * lam - rho / U)
    zero((U + Q + shift) - (U + shift) - Q)
    zero((rho*x / M)**2 - (k*rho*x/U)**2)
    zero((M + Q*lam) * (rho/((U+Q)/k)) - kappa*M)
    # Same raw gain, unequal native dimensionless multipliers.
    assert F(8, 4) * 2 == 4 and F(8, 6) * 2 == F(8, 3)
    print("PASS 1 raw scale, normalized scales, shift and transfer")


def boost():
    # c=1 energy units. Rational boost via rapidity exponential t.
    q, t = s.symbols('Q t', positive=True)
    lam = s.symbols('lambda', real=True)
    g, p = (t + 1/t)/2, (t - 1/t)/2
    B = s.Matrix([[g, p], [p, g]])
    d = s.Matrix([1, 0])
    J = q*((1-lam)*d + lam*B*d)
    for x in J - B*(q*d) - q*(1-lam)*(d-B*d):
        zero(x)
    zero(g*g-p*p-1)
    assert (J - B*(q*d)).subs({t:3, lam:2, q:1}) == s.Matrix([F(2,3),F(4,3)])
    total = q*d
    for sign in (-1, 1):
        ray = q*s.Matrix([1,sign])/2
        before = 2*q*d
        after = before - ray
        for energy, cp in (after, B*after):
            zero(energy**2-cp**2-2*q*q)
        total += after-before
    assert total == s.zeros(2,1) and B*total == s.zeros(2,1)
    print("PASS 2 four-vector defect, nonunit witness, two source recoils")


def wall():
    x,y,z,t = s.symbols('x y z t', real=True)
    coords = [x,y,z]
    phi = (1-x*x-y*y-z*z)**2
    D = s.diag(1,-1,0)
    Pi = phi*D
    g = -t*D*s.Matrix([s.diff(phi,v) for v in coords])
    u = t**2 * (s.diff(phi,x,2)-s.diff(phi,y,2))/2
    for i in range(3):
        zero(g[i].diff(t)+sum(Pi[i,j].diff(v) for j,v in enumerate(coords)))
    zero(Pi.trace())
    zero(u.diff(t)+sum(g[j].diff(v) for j,v in enumerate(coords)))
    assert g.subs(t,0)==s.zeros(3,1)
    r = s.Symbol('r')
    radial = (1-r*r)**2
    mass = 4*s.pi*s.integrate(r**2*radial, (r,0,1))
    # Integral of -x*d_x(phi) by spherical symmetry.
    moment = -4*s.pi*s.integrate(r**3*radial.diff(r), (r,0,1))/3
    assert radial.subs(r,1)==radial.diff(r).subs(r,1)==0
    assert mass == moment == 32*s.pi/105
    print("PASS 3 momentum, energy, boundary and traceless moment")


def exchange():
    X,Y,Z,k = s.symbols('X Y Z k',positive=True)
    n = X+Y+Z
    E = k*(Y**2/n-Y)
    zero(s.diff(E,X)-s.diff(E,Z))
    zero(s.diff(E,Y)-s.diff(E,Z)-k*(2*Y/n-1))
    for point in [(1,0,0),(0,1,0),(0,0,1)]:
        assert E.subs(dict(zip((X,Y,Z),point)))==0
    zero(E.subs(Y,X+Z)+k*(X+Z)/2)
    a,b,c = s.symbols('a b c')
    v = s.Matrix([a,b,c])
    zero((v.T*s.hessian(E,(X,Y,Z))*v)[0]-2*k/n*(b-Y*(a+b+c)/n)**2)
    x,y = s.symbols('x y')
    assert s.diff(y,x)-s.diff(x,y)==0
    assert s.diff(0,y)-s.diff(x,x)==-1
    print("PASS 4 three charges, hidden offset, convexity and curl rejection")


def gaps():
    r,M,S,K = s.symbols('r M S K',positive=True)
    t,d,a,b,Q = s.symbols('t d a b Q',real=True)
    X = r*K/(1+r*t*K)
    loss = S*K/(M+K)
    zero(X/loss - r*M/S*(1+(1/(r*M)-t)*X))
    zero(X/(r*(1-t*X))-K)
    slope = (a-b)*(1-t*Q)/(Q*(a+t)*(b+t))
    zero(slope.diff(t)/slope + Q/(1-t*Q)+1/(a+t)+1/(b+t))
    ratio = (a+t)/(b+t)
    zero((a-ratio*b)/(ratio-1)-t)
    # All readings are held fixed. Vary only the interpretation of energy.
    for T, target in [(F(0),F(1)),(F(1,10),F(5,14)),(-F(1,20),F(55,28))]:
        scales = []
        for m0 in (4,6):
            m = m0/(1+T*m0)
            gain = 12/(1+T*m0)
            scales.append(m)
            for x in (0,2,6):
                true = x/(1-T*x)
                assert 13-gain*true/(m+true) == 13-F(12*x,m0+x)
        assert (scales[1]-scales[0])/(2/(1-2*T)) == target
        assert slope.subs({a:F(1,4),b:F(1,6),Q:2,t:T}) == target
    assert slope.subs({a:F(1,4),b:F(1,6),Q:2,t:F(1,6)}) == F(1,5)
    # Nonpositive displayed slope is possible even with M,S positive.
    for D in (F(0),-F(1,12)):
        T=F(1,8)
        m=1/(D+T)
        assert m>0 and 1-6*T>0
        assert 1/m-T == D
    print("PASS 5 common gap map, signed slopes, three aliases, ratio inversion")


if __name__ == '__main__':
    shape()
    boost()
    wall()
    exchange()
    gaps()
