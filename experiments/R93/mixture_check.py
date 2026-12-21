"""Exact and high precision controls for the R93 convex-dual mixture."""
import mpmath as mp
import sympy as s

beta, lam, z = s.symbols('beta lambda z', real=True)
groot=s.sqrt(1-beta**2)
glc=1-s.Rational(1,2)*s.log(1-beta**2)-beta*s.atanh(beta)
gmix=(1-lam)*groot+lam*glc
assert s.simplify(s.diff(gmix,beta,2)-(-(1-lam)/(1-beta**2)**s.Rational(3,2)-lam/(1-beta**2))) == 0
assert s.simplify(gmix.subs(beta,0)-1)==0
assert s.simplify(s.diff(gmix,beta).subs(beta,0))==0
assert s.simplify(s.diff(gmix,beta,2).subs(beta,0)+1)==0
z_of_beta=s.simplify(-s.diff(gmix,beta))
f_of_beta=s.simplify(gmix-beta*s.diff(gmix,beta))
assert s.simplify(f_of_beta-beta*z_of_beta-gmix)==0
assert s.simplify(s.diff(f_of_beta,beta)-beta*s.diff(z_of_beta,beta))==0

# Series in beta and Legendre-dual energy series in z.
a=(3-lam)/24
b=(15-7*lam)/240
series_g=1-beta**2/2-a*beta**4-b*beta**6
assert s.simplify(s.series(gmix,beta,0,8).removeO()-series_g)==0
f_series=1+z**2/2-a*z**4+(45-39*lam+10*lam**2)*z**6/720
# Direct inverse-series check for generic lambda.
B=s.symbols('B')
zinv=z-4*a*z**3+(48*a**2-6*b)*z**5
z_back=s.series(z_of_beta.subs(beta,zinv),z,0,6).removeO()
assert s.simplify(z_back-z)==0
f_back=s.series(f_of_beta.subs(beta,zinv),z,0,8).removeO()
assert s.simplify(f_back-f_series)==0

# Strict SEED norm. For z_h=atanh(beta)>0, g_logcosh-sech(z_h)
# has derivative sech(z_h)^2*(sinh(z_h)-z_h)>0 and starts at zero.
zh=s.symbols('zh', positive=True, real=True)
F=1+s.log(s.cosh(zh))-zh*s.tanh(zh)-1/s.cosh(zh)
assert s.simplify(s.diff(F,zh)-(s.sinh(zh)-zh)/s.cosh(zh)**2)==0
assert s.limit(F,zh,0)==0

mp.mp.dps=60
def gl(bv):
    return 1-mp.mpf('.5')*mp.log(1-bv*bv)-bv*mp.atanh(bv)
def gr(bv): return mp.sqrt(1-bv*bv)
def gm(bv,lv): return (1-lv)*gr(bv)+lv*gl(bv)
def zbeta(bv,lv): return (1-lv)*bv/mp.sqrt(1-bv*bv)+lv*mp.atanh(bv)
def energy(bv,lv): return bv*zbeta(bv,lv)+gm(bv,lv)
print('beta lambda z(beta) f(z) SEED_norm_residual')
for bv_s in ('.1','.6','.95'):
    bv=mp.mpf(bv_s)
    for lv_s in ('0','.25','.5','1'):
        lv=mp.mpf(lv_s); zz=zbeta(bv,lv); ff=energy(bv,lv)
        recovered=mp.findroot(lambda q:zbeta(q,lv)-zz,(bv-mp.mpf('.001'),bv+mp.mpf('.001')))
        ff_inverse=recovered*zz+gm(recovered,lv)
        assert abs(recovered-bv)<mp.mpf('1e-50') and abs(ff_inverse-ff)<mp.mpf('1e-50')
        norm= bv*bv+gm(bv,lv)**2
        resid=norm-1
        assert abs(ff-(bv*zz+gm(bv,lv)))<mp.mpf('1e-55')
        if lv==0: assert abs(resid)<mp.mpf('1e-55')
        else: assert resid>0
        print(bv_s,lv_s,mp.nstr(zz,14),mp.nstr(ff,14),mp.nstr(resid,14))

# Endpoint map and high-speed norm residual.
for lv_s in ('0','.25','.5','1'):
    lv=mp.mpf(lv_s)
    assert zbeta(mp.mpf('.999999'),lv)>0
    assert zbeta(mp.mpf('.999999'),lv)>zbeta(mp.mpf('.99'),lv)
    endpoint=lv*(1-mp.log(2))
    assert abs(gm(mp.mpf('.999999999999'),lv)-endpoint)<mp.mpf('2e-6')
    print('beta->1 lambda=',lv_s,'g_limit=',mp.nstr(endpoint,16),
          'norm_residual_limit=',mp.nstr(endpoint**2,16))
print('PASS strict concavity, Legendre inverse expansions, SEED norm control and endpoint limits')
