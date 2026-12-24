"""R326 exact constants and a one-variable check. No simulation."""
from mpmath import mp, mpf, sqrt, quad
import sympy as sp
mp.dps=30
Om,Or=mpf('0.315'),mpf('9.2e-5')
def cprime(e):
    OD=1+e-Om-Or          # NEC dark energy: rho_DE(past) >= today
    c=quad(lambda a: sqrt(Or+Om*a+OD*a**4-e*a*a),[0,1])
    tau=quad(lambda a: a*a/sqrt(Or+Om*a+OD*a**4-e*a*a),[0,1])
    return c-e*tau        # tau from the lower bound of E: an upper bound
# window constants: a in [a1/2,a1], U=sqrt(32 eps)/a1, slope g>=72 eps/a1^2
U=sp.sqrt(32)
assert U**2/8==4                      # |a''| >= (a1/8)U^2 = 4 eps/a1
assert 3*2*U < 36                     # 3|H||u| <= 36 eps/a1^2, so u' >= g/2
K=sp.Rational(1,2)+2*4*U/72          # t_out <= a1/(2 sqrt eps)+t_band
assert float(K)<1.13
K=mpf('1.13')
def f(a1,e,h):
    cost=0 if a1<2 else max(0,h*((a1/2)**3-1)/3-e*(a1/2-1)/h)
    return cprime_cache[e]+cost-K*sqrt(e)*a1**2
grid=[1+mpf(i)/50 for i in range(3000)]+[mpf(10)**(mpf(i)/10) for i in range(18,80)]
cprime_cache={}
for e,h in [(mpf('0.001'),mpf('0.1')),(mpf('0.001'),mpf('0.5')),(mpf('0.001'),mpf(1)),(mpf('0.0001'),mpf('0.05'))]:
    cprime_cache[e]=cprime(e)
    m=min(f(a,e,h) for a in grid); assert m>0
    print(f"eps={float(e)} h={float(h)} c'={float(cprime_cache[e]):.4f} min margin={float(m):.3f}")
# negative control: with large curvature the inequality does not exclude closure
e=mpf('0.1'); cprime_cache[e]=cprime(e)
assert min(f(a,e,mpf('0.5')) for a in grid)<0
# kinetic crunch a^3=3K(tc-t): end term a^2 a' = -K, so -[a^2 a']_end=+K>0
t,tc,Kk=sp.symbols('t tc K',positive=True)
a=(3*Kk*(tc-t))**sp.Rational(1,3)
assert sp.simplify(a**2*sp.diff(a,t)+Kk)==0
assert sp.simplify(a*sp.diff(a,t)**2-Kk/(3*(tc-t)))==0
print("PASS R326")
