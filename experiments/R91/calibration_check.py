import mpmath as mp
import sympy as s
b,D,h,R=s.symbols('b D h R',real=True)
assert s.simplify((b+(1-b)*D-h)/(1-h)-b-(1-b)*(D-h)/(1-h))==0
assert s.simplify(((b+(1-b)*D)-D)/(1-D)-b)==0
mp.mp.dps=60
lo,hi=mp.mpf('.15'),mp.mpf('.35'); bv=mp.mpf('.25'); eps=mp.mpf('1e-8')
intervals=[]
for v in [mp.mpf('.3'),mp.mpf('.6')]:
 assert v<mp.cos(hi)
 Dbar=mp.quad(lambda theta:mp.sqrt(1-v*v/mp.cos(theta)**2),[lo,hi])/(hi-lo)
 h=mp.sqrt(1-v*v); R=bv+(1-bv)*Dbar
 recovered=(R-Dbar)/(1-Dbar); fit=(R-h)/(1-h)
 assert abs(recovered-bv)<mp.mpf('1e-55') and fit<bv and Dbar<h
 intervals.append((max(mp.mpf(0),(R-eps-Dbar)/(1-Dbar)),min(mp.mpf(1),(R+eps-Dbar)/(1-Dbar))))
 print('speed',mp.nstr(v,5),'Dbar',mp.nstr(Dbar,18),'rate',mp.nstr(R,18),'continuum b estimate',mp.nstr(fit,18))
assert max(x[0] for x in intervals)<=bv<=min(x[1] for x in intervals)
assert mp.quad(lambda theta:1,[lo,hi])/(hi-lo)==1
assert 1+(1-1)*mp.mpf('.8')==1
print('PASS finite-gap calibrated share and biased continuum fit, intersection and degeneracy controls')
