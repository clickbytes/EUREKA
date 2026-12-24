"""R325 exact identities and quadrature. No simulation."""
import sympy as sp
from mpmath import mp, mpf, sqrt, quad, sin, cos, acos, pi, findroot, log
mp.dps = 30
Om, Or = mpf('0.315'), mpf('9.2e-5'); OL = 1-Om-Or
E2a4 = lambda a: Or+Om*a+OL*a**4            # a^4 E^2
c = quad(lambda a: sqrt(E2a4(a)), [0,1])     # past int a^3 H^2 dt / H0
taup = quad(lambda a: a*a/sqrt(E2a4(a)), [0,1])  # H0 int_past a dt = int_0^1 da/E
H0inv = mpf('977.8')/mpf('67.4')             # Gyr
# symbolic: cycloid obeys a'^2 = eps (am-a)/a
eta,am,eps = sp.symbols('eta am eps', positive=True)
a = am*(1-sp.cos(eta))/2
ad = sp.diff(a,eta)*sp.sqrt(eps)/a
assert sp.simplify((ad**2-eps*(am-a)/a).rewrite(sp.cos)) == 0
assert sp.simplify(a*(eps-ad**2) - eps*(2*a-am)) == 0
F = eta/2+sp.sin(2*eta)/4-sp.sin(eta)
assert sp.simplify(sp.expand_trig(sp.diff(F,eta)-(sp.cos(eta)**2-sp.cos(eta)))) == 0
assert sp.simplify(sp.expand_trig((2*a*a-am*a)-am**2/2*(sp.cos(eta)**2-sp.cos(eta)))) == 0
G = lambda x: x/2+sin(2*x)/4-sin(x)
def path(e, amax, end):
    x0 = acos(1-2/amax)
    J = sqrt(e)*amax**2/2*(G(end)-G(x0))
    T = amax/(2*sqrt(e))*((end-sin(end))-(x0-sin(x0)))
    return J,T,x0
def Tmin(e, end):
    cp = c-e*taup
    am_ = findroot(lambda m: path(e,m,end)[0]-cp, sqrt((4 if end==pi else 2)*cp/(pi*sqrt(e)))+1)
    return path(e,am_,end)[1], am_, cp
# quadrature cross-check of J and T on one path
e=mpf('0.001')
for end in (pi,2*pi):
    T,m,cp = Tmin(e,end)
    x0 = path(e,m,end)[2]
    A = lambda x: m*(1-cos(x))/2
    assert abs(quad(lambda x: e*(2*A(x)-m)*A(x)/sqrt(e),[x0,end])-cp) < mpf('1e-15')
    assert abs(quad(lambda x: A(x)/sqrt(e),[x0,end])-T) < mpf('1e-12')
    # weaker Cauchy-Schwarz bound must not exceed the sharp one
    V = lambda y: (2*y**mpf(1.5)-1) if end==2*pi else (y**mpf(1.5)-1)
    cs = min((cp+sqrt(cp**2+mpf(16)/9*e*y*V(y)**2))/(2*e*y) for y in [1+mpf(i)/100 for i in range(5000)])
    assert cs <= T
    # negative control: 1% less time cannot collect cp on the optimal family
    m2 = findroot(lambda y: path(e,y,end)[1]-T*mpf('0.99'), m)
    assert path(e,m2,end)[0] < cp
# arithmetic only (not a test of the dynamics): closed de Sitter H^2/H0^2 at a=2 exceeds 1
assert (1+e) - e/mpf(4) > 1
print(f"c={float(c):.5f} tau_p={float(taup):.5f} 1/H0={float(H0inv):.3f} Gyr")
def row(e):
    T1,m1,cp=Tmin(e,pi); T2,m2,_=Tmin(e,2*pi)
    h=sqrt(1+e); Th=log(1+h*cp/e)/h
    print(f"eps={float(e):.5f} int_all>={float(c/e):.0f}/H0 int_fut>={float(cp/e*H0inv):.3g} Gyr | rate-premise T>={float(Th*H0inv):.0f} | sharp any-end T>={float(T1*H0inv):.0f} Gyr (amax {float(m1):.2f}) | crunch T>={float(T2*H0inv):.0f} Gyr (amax {float(m2):.2f})")
from mpmath import ncdf, erfinv
for name,mu,s in [("Planck+lens",-10.6,6.5),("Planck+lens+BAO",0.7,1.9),("DESI+CMB LCDM",2.3,1.1),("CPL Pantheon+",1.1,1.3),("CPL Union3",0.6,1.3),("CPL DESY5",0.8,1.3)]:
    mu,s=mpf(str(mu))/1000,mpf(str(s))/1000
    u95=mpf('1.6449')*s-mu; u3=3*s-mu
    # Gaussian conditioned on closed space
    p0=ncdf(-mu/s); q=sqrt(2)*erfinv(2*(mpf('0.05')*p0)-1); tr=-(mu+s*q)
    print(name,"| one-sided95",float(u95),"| 3sigma",float(u3),"| closed-conditioned95",float(tr))
    for x in (u95,u3,tr):
        if x>0: row(x)
for x in ('0.01','0.001','0.0001'): row(mpf(x))
print("PASS R325")
