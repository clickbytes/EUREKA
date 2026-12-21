"""Exact and 50-digit DEC/sound/TOV controls for R94/T03–T04."""
import mpmath as mp
import sympy as s

Gm,K,n,C=s.symbols('Gamma K n C', positive=True)
q=K*n**(Gm-1)
P=K*n**Gm
eps=C*n+P/(Gm-1)
cs2=s.simplify(s.diff(P,n)/s.diff(eps,n))
cdec=q*(Gm-2)/(Gm-1)
csound=Gm*cdec
assert s.simplify((eps-P)/n-(C-cdec))==0
assert s.simplify(cs2-Gm*q/(C+Gm*q/(Gm-1)))==0
assert s.simplify(cs2.subs(C,csound)-1)==0
assert s.simplify(cs2.subs(C,cdec)-Gm/2)==0

for ga in (s.Rational(4,3),s.Rational(5,3)):
    assert s.simplify(cdec.subs(Gm,ga)-csound.subs(Gm,ga)/ga)==0
    # DEC gives the stronger (greater) lower bound for 1<Gamma<2.
    assert s.simplify((cdec-csound).subs(Gm,ga))>0
for ga in (s.Integer(2),s.Integer(3)):
    assert s.simplify((csound-cdec).subs(Gm,ga))>=0
assert s.simplify(cdec.subs(Gm,2))==0 and s.simplify(csound.subs(Gm,2))==0

# C inferred from one causal sound speed; impossible zero and superluminal values.
ss=s.symbols('s', positive=True)
Csol=Gm*q*(1/ss-1/(Gm-1))
assert s.simplify((Gm*q/(Csol+Gm*q/(Gm-1)))-ss)==0

# TOV local inverse and positivity/domain controls.
r,m,Pv,Ep,Pprime,dgeom=s.symbols('r m P epsilon Pprime D', real=True)
A=m+4*s.pi*r**3*Pv
D=r*(r-2*m)
eps_inv=-Pprime*dgeom/A-Pv
assert s.simplify((Pprime+(Ep+Pv)*A/D).subs(Ep,-Pprime*D/A-Pv))==0
assert s.simplify(s.diff(eps_inv,Pprime)+dgeom/A)==0
assert s.simplify(s.diff(eps_inv,dgeom)+Pprime/A)==0

mp.mp.dps=50
gv=mp.mpf('1'); Kv=mp.mpf('1'); nlo=mp.mpf('.5'); nhi=mp.mpf('2')
for ga in (mp.mpf(4)/3,mp.mpf(5)/3,mp.mpf(2),mp.mpf(3)):
    if ga<2:
        cl=Kv*nlo**(ga-1)*(ga-2)/(ga-1)
    elif ga==2:
        cl=mp.mpf(0)
    else:
        cl=ga*Kv*nhi**(ga-1)*(ga-2)/(ga-1)
    # Check DEC and sound-speed caps over a dense numerical control grid.
    min_dec=mp.inf; max_cs=mp.mpf(0)
    for j in range(101):
        nv=nlo+(nhi-nlo)*j/100
        qv=Kv*nv**(ga-1)
        dec=cl-qv*(ga-2)/(ga-1)
        cs=ga*qv/(cl+ga*qv/(ga-1))
        min_dec=min(min_dec,dec); max_cs=max(max_cs,cs)
        assert dec>=-mp.mpf('1e-45') and 0<=cs<=1+mp.mpf('1e-45')
    print('Gamma=',mp.nstr(ga,5),'Cmin=',mp.nstr(cl,18),'min DEC gap=',mp.nstr(min_dec,8),'max cs2=',mp.nstr(max_cs,18))

# TOV manufactured local point and near-horizon conditioning.
rv, mv, pv, ev = mp.mpf(5),mp.mpf(1),mp.mpf('.1'),mp.mpf('.8')
av=mv+4*mp.pi*rv**3*pv; Dv=rv*(rv-2*mv)
pp=-(ev+pv)*av/Dv
evrec=-pp*Dv/av-pv
assert abs(evrec-ev)<mp.mpf('1e-48')
assert pp<0 and rv>2*mv
print('TOV algebraic control Pprime=',mp.nstr(pp,24),'epsilon rec=',mp.nstr(evrec,24),'abs residual=',mp.nstr(abs(evrec-ev),8))
delta=mp.mpf('1e-8'); rh=2*mv+delta; Dh=rh*(rh-2*mv)
assert Dh/av < mp.mpf('1e-7') and av/Dh > mp.mpf('1e7')
assert abs((-Dh/av)*(av/Dh)+1)<mp.mpf('1e-48') # inverse P' sensitivity times forward factor
print('near horizon D/A=',mp.nstr(Dh/av,12),'A/D=',mp.nstr(av/Dh,12))
print('PASS exact TOV inverse, pressure/gradient sign and sound-speed inversion')
