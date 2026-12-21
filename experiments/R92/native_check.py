"""Exact and independent 50-digit checks for R92/T04."""
import mpmath as mp
import sympy as s

th,v=s.symbols('th v', real=True)
D=s.sqrt(1-v**2/s.cos(th)**2)
dD=s.simplify(s.diff(D,th)+v**2*s.sec(th)**2*s.tan(th)/D)
assert dD == 0
k=s.asin(v*s.tan(th)/s.sqrt(1-v**2))
cosk=s.sqrt(1-s.sin(k)**2)
sinom=s.sin(th)/s.sqrt(1-v**2)
group=s.simplify(s.sin(k)*s.cos(th)/sinom)
assert s.simplify(group-v)==0
rateD=s.simplify((cosk*s.sin(th)/sinom)**2)
assert s.simplify(rateD-D**2)==0

z=s.symbols('z', real=True)
Dseries=s.series(s.sqrt(1-z**2/s.cos(th)**2),z,0,6).removeO()
expected=1-z**2*s.sec(th)**2/2-z**4*s.sec(th)**4/8
assert s.simplify(Dseries-expected)==0

mp.mp.dps=50
def phase(theta,speed):
    kk=mp.asin(speed*mp.tan(theta)/mp.sqrt(1-speed**2))
    ww=mp.acos(mp.cos(kk)*mp.cos(theta))
    return ww-speed*kk
def avg(t1,t2,speed):
    return mp.quad(lambda u: mp.sqrt(1-speed**2/mp.cos(u)**2),[t1,t2])/(t2-t1)
def direct(t1,t2,speed):
    return (phase(t2,speed)-phase(t1,speed))/(t2-t1)
I1=(mp.mpf('.2'),mp.mpf('.4'))
I2=(mp.mpf('.6'),mp.mpf('.8'))
for speed in (mp.mpf('.3'),mp.mpf('.6')):
    assert speed<mp.cos(I2[1])
    a1,a2=avg(*I1,speed),avg(*I2,speed)
    assert a1>a2
    bshare=mp.mpf('.25')
    r1=bshare+(1-bshare)*a1; r2=bshare+(1-bshare)*a2
    assert r1>r2
    err1=abs(direct(*I1,speed)-a1); err2=abs(direct(*I2,speed)-a2)
    assert max(err1,err2)<mp.mpf('1e-40')
    print('v=',mp.nstr(speed,5),'Dbar I1=',mp.nstr(a1,20),'I2=',mp.nstr(a2,20),
          'rate ordering=',r1>r2,'phase errors=',mp.nstr(err1,8),mp.nstr(err2,8))

# Rest and fixed b=1 degeneracies, and gap -> 0.
assert avg(*I1,mp.mpf(0)) == 1
for interval in (I1,I2):
    assert mp.mpf(1)+(1-mp.mpf(1))*avg(*interval,mp.mpf('.4')) == 1
theta=mp.mpf('.4'); speed=mp.mpf('.5')
Dpoint=mp.sqrt(1-speed**2/mp.cos(theta)**2)
h=mp.mpf('1e-8')
assert abs(avg(theta,theta+h,speed)-Dpoint)<mp.mpf('1e-8')

# Low-v expansion through v^4, with O(v^6) remainder numerically controlled.
t1,t2=mp.mpf('.2'),mp.mpf('.8'); vv=mp.mpf('.1'); dt=t2-t1
Isec=(mp.tan(t2)-mp.tan(t1))/dt
Iquart=((mp.tan(t2)-mp.tan(t1))+(mp.tan(t2)**3-mp.tan(t1)**3)/3)/dt
approx=1-vv**2*Isec/2-vv**4*Iquart/8
exact=avg(t1,t2,vv)
rem=abs(exact-approx)
assert rem < mp.mpf('1e-4') and rem/vv**6 < mp.mpf('0.2')
print('low-v exact=',mp.nstr(exact,20),'series=',mp.nstr(approx,20),'abs residual=',mp.nstr(rem,8),'res/v^6=',mp.nstr(rem/vv**6,8))

# Strict near-boundary control: admissible just inside; equality is excluded.
tb=mp.mpf('.6'); vb=mp.mpf('.824')
assert vb<mp.cos(tb)
assert mp.sqrt(1-vb**2/mp.cos(tb)**2)>0
print('PASS strict domain, rest/b=1 controls, gap limit and low-speed expansion')
