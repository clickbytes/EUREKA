import sympy as s
import mpmath as mp
r,mu,A,B,b,d,h=s.symbols('r mu A B b d h',real=True)
f=(A*s.exp(-mu*r)+B)/r
y=f+b; J=-s.diff(f,r)+d
assert s.simplify(r*J-y-(mu*A*s.exp(-mu*r)+d*r-b))==0
Jn=-h*s.diff(f,r)+d
assert s.simplify(r*Jn-y-(h*mu*A*s.exp(-mu*r)+(h-1)*f+d*r-b))==0
assert s.simplify((r*J-y+b-d*r).subs(mu,0))==0
# Exact offset-cancelling difference with known derivative calibration.
step=s.symbols('step',positive=True)
z=mu*A*s.exp(-mu*r)+d*r-b
second=s.simplify(z.subs(r,r+2*step)-2*z.subs(r,r+step)+z)
assert s.simplify(second-mu*A*s.exp(-mu*r)*(s.exp(-mu*step)-1)**2)==0
# Alternative range with identical two clock and force measurements.
mp.mp.dps=50
rs=[mp.mpf(2),mp.mpf(3)]
mu0=mp.mpf('0.5'); A0=mp.mpf(2); B0=mp.mpf(1); b0=mp.mpf('0.1'); h0=mp.mpf(1)
y0=[(A0*mp.exp(-mu0*x)+B0)/x+b0 for x in rs]
J0=[h0*(A0*mp.exp(-mu0*x)*(1+mu0*x)+B0)/x**2 for x in rs]
mu1=mp.mpf('0.55')
mat=mp.matrix([[mp.exp(-mu1*x)*(1+mu1*x),1] for x in rs]); ab=mp.lu_solve(mat,mp.matrix([x*x*j for x,j in zip(rs,J0)]))
mat2=mp.matrix([[(ab[0]*mp.exp(-mu1*x)+ab[1])/x,1] for x in rs]); invh,b1=mp.lu_solve(mat2,mp.matrix(y0)); h1=1/invh; A1,B1=ab/h1
assert min(h1,A1,B1)>0
ys=[(A1*mp.exp(-mu1*x)+B1)/x+b1 for x in rs]
js=[h1*(A1*mp.exp(-mu1*x)*(1+mu1*x)+B1)/x**2 for x in rs]
err=max(abs(a-b) for a,b in zip(ys+js,y0+J0))
assert err<mp.mpf('1e-45')
print('PASS derivative cancellation, offset and unknown gain identities')
print('alternative mu, A, B, b, h',*[mp.nstr(v,14) for v in [mu1,A1,B1,b1,h1]],'max abs residual',mp.nstr(err,8))
