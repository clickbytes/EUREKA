"""Exact affine-band and hidden-oscillation controls for R92/T03."""
import mpmath as mp
import sympy as s

U, U0, h, amp, p, Pscale, n = s.symbols('U U0 h amp p P n', positive=True, real=True)
g = s.tanh(p/Pscale)
H = U + amp*g*s.sin(2*s.pi*(U-U0)/h)
rate = s.diff(H,U)
vel = s.diff(H,p)
curv = s.diff(H,U,2)
assert s.simplify(H.subs(p,0)-U) == 0
assert s.simplify(rate-(1+amp*g*2*s.pi/h*s.cos(2*s.pi*(U-U0)/h))) == 0
assert s.simplify(vel-amp/Pscale/s.cosh(p/Pscale)**2*s.sin(2*s.pi*(U-U0)/h)) == 0
assert s.simplify(curv+amp*g*(2*s.pi/h)**2*s.sin(2*s.pi*(U-U0)/h)) == 0

# Equally spaced measurements see exactly H(U_j)=U_j, while rates vary.
for j in range(5):
    uj=U0+j*h
    assert s.simplify(H.subs(U,uj)-uj) == 0
assert s.simplify(rate.subs(U,U0)-rate.subs(U,U0+h/2)) != 0

# An unbounded-curvature family retains positive rate and bounded velocity.
ampn=1/(4*s.pi*n); hn=s.Integer(1); U0n=s.Integer(10)
Hn=U+ampn*g*s.sin(2*s.pi*n*(U-U0n))
Rn=s.diff(Hn,U)
Vn=s.diff(Hn,p)
Cn=s.diff(Hn,U,2)
for j in range(5):
    sample=U0n+s.Integer(j)/n
    assert s.simplify(Hn.subs(U,sample)-sample) == 0
assert s.simplify(Rn.subs(U,U0n)-1-s.tanh(p/Pscale)/2) == 0
assert s.simplify(Rn.subs(U,U0n+1/(2*n))-1+s.tanh(p/Pscale)/2) == 0
assert s.simplify(Cn.subs(U,U0n+1/(4*n))+s.pi*n*s.tanh(p/Pscale)) == 0
assert s.simplify(Vn) == ampn/Pscale/s.cosh(p/Pscale)**2*s.sin(2*s.pi*n*(U-U0n))

# 50-digit quadrature independently reproduces the integral remainder and
# verifies the midpoint/secant affine bounds for a finite instance.
mp.mp.dps=60
pval=mp.mpf('.5'); Pval=mp.mpf(1); eps=mp.mpf('.05'); hv=mp.mpf(1)
gv=mp.tanh(pval/Pval); A=eps*gv*2*mp.pi/hv; spread=2*A
uc=mp.mpf(12); utest=mp.mpf('12.25'); u0v=mp.mpf(10)
rv=lambda x: 1+eps*gv*2*mp.pi*mp.cos(2*mp.pi*(x-u0v)/hv)
resid=mp.quad(lambda x:rv(x)-1,[uc,utest])
exact=eps*gv*(mp.sin(2*mp.pi*(utest-u0v)/hv)-mp.sin(2*mp.pi*(uc-u0v)/hv))
assert abs(resid-exact)<mp.mpf('1e-50')
assert abs(resid)<=spread*(mp.mpf(14)-mp.mpf(10))/4
assert 1-A>0 and eps/Pval < 1
print('sampled values U=10,11,12,13,14 match the affine H=U exactly')
print('p=0.5, eps=0.05, h=1: derivative spread=',mp.nstr(spread,18),
      'rate minimum=',mp.nstr(1-A,18),'global |v| bound=',mp.nstr(eps/Pval,18))
print('midpoint residual by 60-digit quadrature=',mp.nstr(resid,18),
      'closed form=',mp.nstr(exact,18),'affine bound=',mp.nstr(spread,18))
print('hidden frequency n: rate in [1/2,3/2], |v|<=1/(4*pi*n),')
print('curvature amplitude pi*n is unbounded while all integer samples stay affine')
print('PASS affine integral bounds, finite-sample hidden oscillation, positive rate and bounded velocity')
