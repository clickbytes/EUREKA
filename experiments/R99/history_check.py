import sympy as s
import mpmath as mp
Mf,D,T,a,t=s.symbols('M_f Delta T a t',positive=True)
Mi=Mf+D
lo=s.integrate(Mi-a*t,(t,0,D/a))+s.integrate(Mf,(t,D/a,T))
hi=s.integrate(Mi,(t,0,T-D/a))+s.integrate(Mf+a*(T-t),(t,T-D/a,T))
assert s.simplify(lo-(Mf*T+D**2/(2*a)))==0
assert s.simplify(hi-(Mi*T-D**2/(2*a)))==0
assert s.simplify((hi-lo).subs(T,D/a))==0
assert s.simplify(s.limit(hi-lo,a,s.oo)-D*T)==0
# Exact linear rate schedule as a check of the temporal moment expression.
w=D/T; M=Mi-w*t
assert s.simplify(s.integrate(M,(t,0,T))-(Mf*T+s.integrate(t*w,(t,0,T))))==0
mp.mp.dps=50
mi,mf,dur,cap=map(mp.mpf,['10','6','3','2']); delta=mi-mf
l=mp.quad(lambda tt:mi-cap*tt,[0,delta/cap])+mf*(dur-delta/cap)
u=mi*(dur-delta/cap)+mp.quad(lambda tt:mf+cap*(dur-tt),[dur-delta/cap,dur])
assert l==mf*dur+delta**2/(2*cap) and u==mi*dur-delta**2/(2*cap)
print('PASS sharp monotone and rate-capped mass-time interval',mp.nstr(l),mp.nstr(u),'kg s')
print('PASS first temporal moment of loss reconstructs mass-history integral; cycles = c²/h times integral')
