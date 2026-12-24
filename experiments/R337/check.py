"""R337: price of the closure. Exact identities, one quadrature control. No simulation."""
import sympy as sp
from mpmath import mp,mpf,sqrt,quad,log,findroot,pi
mp.dps=20
Om,Or=mpf('0.315'),mpf('9.2e-5'); C,R=3*Om,3*Or
def build(k,at):
    rb=3*(1+k-Om-Or)*(1+at**-6); P=sqrt(2*rb)*at**3
    g=lambda a: C/(3*a)+R/(3*a*a)+a*a*rb/(1+(a/at)**6)/3-k
    # critical constant: minimise over a of 3(-g)/a^2
    h=lambda a:-3*g(a)/a**2
    lo,hi=C/(3*k)*1.05,C/k*3
    for _ in range(100):
        m1=lo+(hi-lo)/3;m2=hi-(hi-lo)/3
        if h(m1)<h(m2): lo=m1
        else: hi=m2
    As,Lc=lo,h(lo)
    free=lambda a,L: C/(3*a)+R/(3*a*a)+P*P/(6*a**4)+L*a*a/3-k
    def J(x,Xc):
        L=Lc*(1-x)
        fe=lambda a:g(a)+L*a*a/3
        l,u=C/(3*k),As
        for _ in range(110):
            m=(l+u)/2
            if fe(m)>0:l=m
            else:u=m
        A=l
        # a=A-s^2 removes the turn singularity
        def I(f,a0,pts):
            return quad(lambda s:(lambda a:a*(k-f(a))/sqrt(f(a))*2*s)(A-s*s),sorted(set([0]+[sqrt(A-p) for p in pts if a0<=p<A]+[sqrt(A-a0)])),maxdegree=6)
        ie=I(fe,mpf('1e-12'),[mpf('1e-12'),mpf('1e-4'),mpf('.01'),1,at/2,at,2*at,100,A/2,A*mpf('.9'),A*mpf('.999')])
        # collapse: same as expansion above a=100, free field below
        hi_part=I(fe,100,[100,A/2,A*mpf('.9'),A*mpf('.999')])
        # cut: total density 3(H^2+k/a^2)=3X
        l,u=mpf('1e-60'),mpf(1)
        for _ in range(250):
            m=sqrt(l*u)
            if (free(m,L)+k)/m**2>Xc:l=m
            else:u=m
        ac=l
        nodes=[ac]+[ac*10**j for j in range(1,60) if ac*10**j<100]+[mpf(100)]
        lo_part=sum(quad(lambda t:(lambda a:a*a*(k-free(a,L))/sqrt(free(a,L)))(mp.e**t),[log(p),log(q)]) for p,q in zip(nodes,nodes[1:]))
        return mp.re(ie+hi_part+lo_part-ac**2*sqrt(free(ac,L))),A,ac
    return J,Lc,As,P

# F03. The free collapse function is strictly convex for L >= 0.
a,C_,R_,K,L,k_=sp.symbols("a C R K L k",positive=True)
f=C_/(3*a)+R_/(3*a**2)+K**2/a**4+L*a**2/3-k_
assert sp.simplify(f.diff(a,2)-(2*C_/(3*a**3)+2*R_/a**4+20*K**2/a**6+2*L/3))==0
# Dust only: the double zero is a = C/(2k), L = 4k^3/C^2, and f'' = 2L there.
fd=C_/(3*a)+L*a**2/3-k_
s={a:C_/(2*k_),L:4*k_**3/C_**2}
assert sp.simplify(fd.subs(s))==0 and sp.simplify(fd.diff(a).subs(s))==0
assert sp.simplify(fd.diff(a,2).subs(s)-2*s[L])==0
# The free field: rho = P^2/(2a^6), so a^2 rho/3 = K^2/a^4 with K = P/sqrt6.
P_=sp.sqrt(6)*K
assert sp.simplify(a**2*P_**2/(2*a**6)/3-K**2/a**4)==0

J,Lc,As,P=build(mpf('0.001'),mpf('10.169229'))
for X in (mpf('1e60'),mpf('6e122')):
    j0=J(mpf(1),X)[0]; j1=J(mpf('1e-4'),X)[0]
    assert j0<0<j1          # negative control: at L=0 (no slow stage) the closure fails
    print(f"X={float(X):.0e}  J(L=0)={float(j0):.0f}  J(L=Lc(1-1e-4))={float(j1):.0f}")
# the roots quoted in NOTES
for X,x in ((mpf('1e60'),mpf('0.02')),(mpf('6e122'),mpf('0.001'))):
    assert J(x*mpf('1.1'),X)[0]<0<J(x*mpf('0.9'),X)[0]
# Corrections (review 1). A negative floor L has p - rho = -2L > 0, so w > 1.
u_,Lf=sp.symbols("u L_f")
assert sp.expand((u_**2/2-Lf)-(u_**2/2+Lf))==-2*Lf
# The closeness to L_c is not general: x = 1 - L/L_c.
J2=build(mpf('0.001'),mpf(2))[0]
assert J2(mpf(1),mpf('1e60'))[0]>0>J2(mpf(17),mpf('1e60'))[0]      # root has L < 0
J6=build(mpf('0.001'),mpf(6))[0]
assert J6(mpf(1),mpf('1e60'))[0]<0<J6(mpf('0.9'),mpf('1e60'))[0]   # root far from critical
print(f"K={float(P/sqrt(6)):.0f} Lc={float(Lc):.3g}")
print("PASS R337")
