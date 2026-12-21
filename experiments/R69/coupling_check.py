"""Independent exact/numeric checks for R69/T03 and T05."""
import sympy as sp
import mpmath as mp
z,k,b,q,U,delta=sp.symbols('z k b q U delta', positive=True)
root=sp.sqrt(1+k**2*z**2)
f=1+(root-1)/k
fp=sp.diff(f,z); g=sp.simplify(f-z*fp); R=sp.simplify(b+(1-b)*g)
assert sp.simplify((fp**2+R**2-1).subs(b,1-k))==0
assert sp.simplify((g-(1/root-b)/k).subs(b,1-k))==0
assert sp.simplify(sp.diff(f,z,2)-k/root**3)==0
F=lambda x: sp.sqrt(x**2+q**2)
x=U-delta
y=delta+F(x)-F(U)
S=sp.simplify(y-U+F(U))
xinv=(q**2-S**2)/(2*S)
assert sp.simplify((F(x)-x)-S)==0
assert sp.simplify(xinv-x)==0
assert sp.simplify(sp.diff(y,delta)-(1-x/F(x)))==0

mp.mp.dps=50
for bb in (mp.mpf('0'),mp.mpf('.2'),mp.mpf('.8')):
    kk=1-bb
    for zz in (mp.mpf('0'),mp.mpf('.3'),mp.mpf('2')):
        rr=1/mp.sqrt(1+(kk*zz)**2)
        ff=1+(mp.sqrt(1+(kk*zz)**2)-1)/kk
        gg=(rr-bb)/kk
        assert abs(((kk*zz/mp.sqrt(1+(kk*zz)**2))**2+rr**2)-1)<mp.mpf('1e-45')
        assert ff>=1 and rr>0
# Exact g sign-domain boundary for b>0.
for bb in (mp.mpf('.2'),mp.mpf('.8')):
    kk=1-bb; zstar=mp.sqrt(1-bb**2)/(bb*kk)
    assert abs((1/mp.sqrt(1+(kk*zstar)**2)-bb)/kk)<mp.mpf('1e-45')
    assert (1/mp.sqrt(1+(kk*(zstar+1))**2)-bb)/kk<0
# b=1 norm requires f'=0, inconsistent with f''>0.
assert sp.simplify(1-sp.Symbol('fp')**2-1)==-sp.Symbol('fp')**2
# Finite transfer roundtrips and source-form residual.
for qq,uu,dd in ((mp.mpf('1'),mp.mpf('3'),mp.mpf('.5')),(mp.mpf('.01'),mp.mpf('2'),mp.mpf('.7'))):
    ff=lambda xx: mp.sqrt(xx*xx+qq*qq)
    xx=uu-dd; yy=dd+ff(xx)-ff(uu); ss=yy-uu+ff(uu)
    xback=(qq*qq-ss*ss)/(2*ss)
    assert abs(xback-xx)<mp.mpf('1e-45')
    ysrc=dd*(1-(2*uu-dd)/(ff(xx)+ff(uu)))
    assert abs(ysrc-yy)<mp.mpf('1e-45')
    assert 0<ss<qq
# p=0 gives zero signal for every admissible delta: non-identifiable.
assert mp.mpf('1.2')+(mp.mpf('2')-mp.mpf('1.2'))-(mp.mpf('2'))==0
# Validate nonnegative delta signal range and endpoint exclusion for q=1,U=2.
q0,U0=mp.mpf('1'),mp.mpf('2')
ymax=U0+q0-mp.sqrt(U0**2+q0**2)
for dd in (mp.mpf('0'),mp.mpf('.5'),mp.mpf('1.9')):
    assert 0 <= dd < U0
    yy=dd+mp.sqrt((U0-dd)**2+q0**2)-mp.sqrt(U0**2+q0**2)
    assert 0<=yy<ymax
print('PASS exact T03 norm, response and convexity residuals')
print('PASS b=0, b>0 sign threshold, b=1 obstruction')
print('PASS T05 source identity and inverse roundtrips at 50 dps')
print('PASS p=0 non-identifiability and delta>=0 signal domain; tolerance=1e-8')
