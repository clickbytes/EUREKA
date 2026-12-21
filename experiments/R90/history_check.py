import sympy as s
import mpmath as mp
t=s.symbols('t',real=True)
assert s.integrate(1+s.sin(s.pi*t/2)**2,(t,0,2))==3
assert (1+s.sin(s.pi*t/2)**2).subs(t,0)==1
assert (1+s.sin(s.pi*t/2)**2).subs(t,2)==1
A,b=s.symbols('A b',positive=True)
assert s.simplify(s.log(A**(1+b)/A)-b*s.log(A))==0
mp.mp.dps=60
p,q=3,2
for _ in range(8):
 assert p*p-2*q*q==1
 chord=abs(mp.exp(2j*mp.pi*mp.sqrt(2)*q)-1)
 assert chord<=2*mp.pi/(p+mp.sqrt(2)*q)+mp.mpf('1e-50')
 p,q=3*p+4*q,2*p+3*q
print('PASS Pell near-alias; q=',q)
# Exact interval test for normalized measured phases and chord error.
freqs=[mp.mpf(1),mp.sqrt(2)]; tau=mp.mpf('3.25'); T=mp.mpf(10); err=mp.mpf('.001')
delta=2*mp.asin(err/2)
def intervals(f):
 theta=mp.fmod(2*mp.pi*f*tau,2*mp.pi)
 values=[]
 for n in range(-1,int(mp.ceil(f*T))+2):
  lo=max(mp.mpf(0),(theta+2*mp.pi*n-delta)/(2*mp.pi*f))
  hi=min(T,(theta+2*mp.pi*n+delta)/(2*mp.pi*f))
  if lo<=hi: values.append((lo,hi))
 return values
v1,v2=map(intervals,freqs)
feasible=[(max(a,c),min(b,d)) for a,b in v1 for c,d in v2 if max(a,c)<=min(b,d)]
assert len(v1)>1 and len(feasible)==1 and feasible[0][0]<=tau<=feasible[0][1]
print('PASS equal endpoint distinct histories; single-channel aliases',len(v1),'joint interval',*[mp.nstr(x,20) for x in feasible[0]])
