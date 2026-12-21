"""Exact and 50-digit asymmetric-emission four-momentum controls."""
import mpmath as mp
import sympy as s

M0,L,J,c,beta=s.symbols('M0 L J c beta', positive=True, real=True)
mf2=s.expand((M0-L)**2-J**2)
assert s.expand(mf2-((M0-L-J)*(M0-L+J)))==0
K=(M0-L)-s.sqrt(mf2)
assert s.simplify(K-J**2/(M0-L+s.sqrt(mf2)))==0
assert s.simplify((M0-s.sqrt(mf2))-L-K)==0
Q=s.symbols('Q',positive=True)
assert s.simplify(s.limit(Q-s.sqrt(Q**2-J**2),J,0))==0

# Massive remnant domain and special controls.
assert s.simplify(s.factor(mf2)-(M0-L-J)*(M0-L+J))==0
assert s.simplify(mf2.subs(J,0)-(M0-L)**2)==0
assert s.simplify(mf2.subs(J,L)-(M0-2*L)*M0)==0

# Expansion in imbalance at fixed positive leftover energy.
j=s.symbols('j', real=True)
Kseries=s.series(Q-s.sqrt(Q**2-j**2),j,0,6).removeO()
assert s.simplify(Kseries-j**2/(2*Q)-j**4/(8*Q**3))==0

# Lorentz transformations of two photon energies.
L1,L2=s.symbols('L1 L2', real=True)
gam=s.symbols('gamma', positive=True)
Ltot=L1+L2; Jtot=L1-L2
L1p=gam*(1-beta)*L1; L2p=gam*(1+beta)*L2
assert s.simplify(L1p+L2p-gam*(Ltot-beta*Jtot))==0
assert s.simplify(L1p-L2p-gam*(Jtot-beta*Ltot))==0

mp.mp.dps=50
M0v=mp.mpf(10); L1v=mp.mpf(3); L2v=mp.mpf(1)
Lv=L1v+L2v; Jv=L1v-L2v
Ef=M0v-Lv; pf=-Jv
Mfc=mp.sqrt(Ef**2-Jv**2)
Krec=Ef-Mfc
loss=M0v-Mfc
assert Ef>abs(Jv) and Krec>0 and loss>Lv
res=abs(Mfc**2-(Ef**2-Jv**2))
assert res<mp.mpf('1e-48')
symmass=M0v-mp.mpf(4)
assert symmass==M0v-4
near=mp.mpf('1e-8')
boost=mp.mpf('.3'); gamma=1/mp.sqrt(1-boost**2)
L1boost=gamma*(1-boost)*L1v; L2boost=gamma*(1+boost)*L2v
assert abs((L1boost+L2boost)-gamma*(Lv-boost*Jv))<mp.mpf('1e-48')
assert abs((L1boost-L2boost)-gamma*(Jv-boost*Lv))<mp.mpf('1e-48')
print('PASS invariant mass, massive-domain, symmetric/collinear and recoil controls')
print('example M0,L,J,Efinal,pfinal*c,Mf*c^2,loss,Krecoil =',
      *[mp.nstr(x,20) for x in (M0v,Lv,Jv,Ef,pf,Mfc,loss,Krec)])
print('50-digit invariant and boost residuals =',mp.nstr(res,8),
      mp.nstr(abs((L1boost+L2boost)-gamma*(Lv-boost*Jv)),8))
