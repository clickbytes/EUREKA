"""Exact and independent 50-digit quadrature checks for R91/T04."""
import mpmath as mp
import sympy as s

k,th,v=s.symbols('k th v', real=True)
om=s.acos(s.cos(k)*s.cos(th))
sinom=s.sqrt(1-s.cos(k)**2*s.cos(th)**2)
vk=s.sin(k)*s.cos(th)/sinom
Dk=s.cos(k)*s.sin(th)/sinom
assert s.simplify(s.diff(om,k)-vk) == 0
assert s.simplify(s.diff(om,th)-Dk) == 0
kfix=s.asin(v*s.tan(th)/s.sqrt(1-v**2))
sin_k=s.sin(kfix)
cos_k=s.sqrt(1-sin_k**2)
sin_om=s.sin(th)/s.sqrt(1-v**2)
vsub=s.simplify(sin_k*s.cos(th)/sin_om)
assert s.simplify(vsub-v) == 0
D2=s.simplify((cos_k*s.sin(th)/sin_om)**2)
assert s.simplify(D2-(1-v**2/s.cos(th)**2)) == 0
assert s.simplify((1-v**2/s.cos(th)**2)-(1-v**2)+v**2*s.tan(th)**2) == 0

mp.mp.dps=50
def phase(theta, speed):
    kk=mp.asin(speed*mp.tan(theta)/mp.sqrt(1-speed**2))
    ww=mp.acos(mp.cos(kk)*mp.cos(theta))
    return ww-speed*kk
def secant(theta1,theta2,speed):
    return (phase(theta2,speed)-phase(theta1,speed))/(theta2-theta1)
def quad(theta1,theta2,speed):
    return mp.quad(lambda z: mp.sqrt(1-speed**2/(mp.cos(z)**2)),[theta1,theta2])/(theta2-theta1)

cases=[('finite',mp.mpf('.2'),mp.mpf('.8'),mp.mpf('.3')),
       ('small-gap',mp.mpf('.4'),mp.mpf('.4001'),mp.mpf('.5')),
       ('near-boundary',mp.mpf('.58'),mp.mpf('.60'),mp.mpf('.824')),
       ('rest',mp.mpf('.2'),mp.mpf('.8'),mp.mpf('0'))]
for name,t1,t2,speed in cases:
    assert abs(speed)<mp.cos(max(t1,t2))
    sec=secant(t1,t2,speed); integ=quad(t1,t2,speed)
    err=abs(sec-integ); scale=max(mp.mpf(1),abs(sec),abs(integ))
    assert err/scale < mp.mpf('1e-40')
    if speed==0: assert abs(sec-1)<mp.mpf('1e-45')
    elif t2>t1: assert mp.sqrt(1-speed**2/mp.cos(t1)**2)>sec>mp.sqrt(1-speed**2/mp.cos(t2)**2)
    print(name,'secant=',mp.nstr(sec,24),'quad=',mp.nstr(integ,24),'abs err=',mp.nstr(err,8),'norm err=',mp.nstr(err/scale,8))

# Small theta converges to the continuum factor; domain edge is strictly excluded.
speed=mp.mpf('.6'); small=mp.mpf('1e-5')
assert abs(mp.sqrt(1-speed**2/mp.cos(small)**2)-mp.sqrt(1-speed**2)) < mp.mpf('1e-9')
edge=mp.acos(mp.mpf('.7'))
assert mp.mpf('.7') < mp.cos(edge-mp.mpf('1e-8'))
print('PASS exact fixed-speed inverse, group derivative, D^2 identity and P026 continuum comparison')
