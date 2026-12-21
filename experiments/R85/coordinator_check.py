"""Independent local curvature determinant and FLRW conservation controls."""
import sympy as s
kappa,xi,phi,X,V,Vp=s.symbols('kappa xi phi X V Vp',real=True)
F=1/kappa-xi*phi**2
M=s.Matrix([[kappa*F,6*kappa*xi*phi],[-xi*phi,1]])
D=1+kappa*xi*(6*xi-1)*phi**2
assert s.simplify(M.det()-D)==0
# Exact critical witness with kappa=1, xi=1/12, phi=sqrt(24).
critical={kappa:1,xi:s.Rational(1,12),phi:s.sqrt(24)}
Mc=M.subs(critical)
assert Mc.rank()==1
assert Mc.row_join(s.zeros(2,1)).rank()==1
assert Mc.row_join(s.Matrix([1,0])).rank()==2
# Flat FLRW, independently compute rho and pressure of full Hilbert tensor.
t=s.symbols('t',real=True); H=s.symbols('H',real=True)
f=s.Function('phi')(t); v=s.Function('V')(f)
fd=s.diff(f,t); R=12*H*H
rho=fd**2/2+v+xi*(3*H*H*f*f+3*H*s.diff(f*f,t))
p=fd**2/2-v-xi*(3*H*H*f*f+s.diff(f*f,t,2)+2*H*s.diff(f*f,t))
res=fd*(s.diff(f,t,2)+3*H*fd+s.diff(v,f)+xi*R*f)
assert s.simplify(s.diff(rho,t)+3*H*(rho+p)-res)==0
m2=s.symbols('m2',real=True)
subs={v:m2*f*f/2,s.diff(v,f):m2*f,H:1}
profile=s.exp(-t)
onshell=s.simplify(res.subs(subs).subs(f,profile).doit().subs(m2,2-12*xi))
assert onshell==0
truncated_rho=rho-3*xi*H*H*f*f
truncated_p=p+3*xi*H*H*f*f
bad=s.simplify((s.diff(truncated_rho,t)+3*H*(truncated_rho+truncated_p)).subs(subs).subs(f,profile).doit().subs(m2,2-12*xi))
assert s.simplify(bad-6*xi*s.exp(-2*t))==0
print('PASS independent curvature rank; full FLRW conservation; omitted Einstein term residual',bad)
