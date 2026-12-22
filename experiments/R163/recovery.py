"""Signs in the power transform, magnitude kernel and oscillation control."""
import sympy as sp

s,x,t,c,b,k,w,L,N=sp.symbols('s x t c b k w L N', real=True, nonzero=True)
S=sp.Function('a')(t)*sp.Function('q')(x)
cap=s-b*x/c
assert sp.simplify(S.subs(t,cap).diff(x) -
                   (S.diff(x)-b*S.diff(t)/c).subs(t,cap))==0
assert sp.expand(w*s-(w*t+k*x).subs({t:cap,k:w*b/c}))==0
assert sp.expand((-k**2+b**2*w**2/c**2).subs(k,w*b/c))==0
assert sp.expand_trig(sp.cos(2*N*x/L)+1-2*sp.cos(N*x/L)**2)==0
assert sp.diff(L*sp.sin(N*x/L)/N,x)==sp.cos(N*x/L)
print("PASS tilted divergence, Fourier slice sign, fixed-speed kernel and oscillation")
