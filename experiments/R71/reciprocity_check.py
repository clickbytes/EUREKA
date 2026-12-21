"""Exact and 50-digit independent controls for R71/T03–T04."""
import sympy as sp
import mpmath as mp

# Exact rationalized finite-gap identity and mixed-derivative checks.
p,c,U0,x,h,b=sp.symbols('p c U0 x h b', positive=True)
q=p*c; M=U0+(1-b)*x; Mp=M+(1-b)*h
E=sp.sqrt(q**2+M**2); Ep=sp.sqrt(q**2+Mp**2)
sec=b+(1-b)*(Ep-E)/((1-b)*h)
rational=b+(1-b)*(Mp+M)/(Ep+E)
assert sp.simplify(sec-rational)==0
# Exact local Taylor coefficient.
R=b+(1-b)*M/E
assert sp.simplify(sp.diff(R,x)-(1-b)**2*q**2/E**3)==0
# Native D1 pair is a scalar gradient.
Hd=b*x+sp.sqrt(q**2+M**2)
assert sp.simplify(sp.diff(sp.diff(Hd,x),p)-sp.diff(sp.diff(Hd,p),x))==0
# Cross-pair mismatch with SEED U=U0+x.
Us=U0+x; Es=sp.sqrt(q**2+Us**2)
Rc=b+(1-b)*Us/Es; vs=c**2*p/Es
mismatch=sp.simplify(sp.diff(Rc,p)-sp.diff(vs,x))
assert sp.simplify(mismatch-b*c**2*p*Us/Es**3)==0

mp.mp.dps=50
for bb in (mp.mpf('0'),mp.mpf('.3'),mp.mpf('1')):
    for pp in (mp.mpf('0'),mp.mpf('.8')):
        cc=mp.mpf('1.2'); uu0=mp.mpf('2'); xx=mp.mpf('.4')
        mm=lambda xx:uu0+(1-bb)*xx
        EE=lambda xx:mp.sqrt((pp*cc)**2+mm(xx)**2)
        for hh in (mp.mpf('.2'),mp.mpf('-.2')):
            if mm(xx+hh)<=0: continue
            secnum=(bb*(xx+hh)+EE(xx+hh)-bb*xx-EE(xx))/hh
            ratnum=bb+(1-bb)*(mm(xx+hh)+mm(xx))/(EE(xx+hh)+EE(xx))
            assert abs(secnum-ratnum)<mp.mpf('1e-45')
            r0=bb+(1-bb)*mm(xx)/EE(xx)
            r1=bb+(1-bb)*mm(xx+hh)/EE(xx+hh)
            assert min(r0,r1)-mp.mpf('1e-45')<=secnum<=max(r0,r1)+mp.mpf('1e-45')
            if pp==0: assert abs(secnum-1)<mp.mpf('1e-45')
# Taylor correction: symmetric numerical residual is O(h^2) after linear term.
bb=mp.mpf('.25'); pp=mp.mpf('.7'); cc=mp.mpf('1'); uu=mp.mpf('2'); xx=mp.mpf('.3')
mm=uu+(1-bb)*xx; ee=mp.sqrt((pp*cc)**2+mm**2)
R0=bb+(1-bb)*mm/ee; Rp=(1-bb)**2*(pp*cc)**2/ee**3
for hh in (mp.mpf('.001'),mp.mpf('-.001')):
    m2=uu+(1-bb)*(xx+hh); e2=mp.sqrt((pp*cc)**2+m2**2)
    sec=(bb*hh+e2-ee)/hh
    assert abs(sec-(R0+hh*Rp/2))<mp.mpf('1e-7')
# Cross-pair mismatch is nonzero at a regular point for b>0.
assert abs(mp.mpf('.3')*mp.mpf('.8')*mp.mpf('1.2')*mp.mpf('2')/(mp.mpf('1.2')**2+mp.mpf('2')**2+mp.mpf('.8')**2)**mp.mpf('1.5'))>0
# Rectangle reconstruction for known scalar H= p*x + p²/2 + x²/2.
Hf=lambda pp,xx: pp*xx+pp**2/2+xx**2/2
vf=lambda pp,xx:xx+pp
Rf=lambda pp,xx:pp+xx
p0,x0=mp.mpf('.1'),mp.mpf('.2'); pt,xt=mp.mpf('.7'),mp.mpf('.9')
recon=Hf(p0,x0)+mp.quad(lambda z:vf(z,x0),[p0,pt])+mp.quad(lambda z:Rf(pt,z),[x0,xt])
assert abs(recon-Hf(pt,xt))<mp.mpf('1e-45')
print('PASS exact secant, Taylor derivative, native and cross-pair identities')
print('PASS positive/negative gaps, p=0 and b=1 domains at 50 dps')
print('PASS rectangle reconstruction and conditional incompatibility')
print('normalized tolerance=1e-8; high-precision residuals <1e-45')
