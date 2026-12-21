import sympy as s
import mpmath as mp
p,U,c,b,U0=s.symbols('p U c b U0',positive=True)
E=s.sqrt(U**2+c*c*p*p); v=s.diff(E,p); R=b+(1-b)*U/E
assert s.simplify(s.diff(R,p)-s.diff(v,U)-b*c*c*p*U/E**3)==0
M=(1-b)*U+b*U0; H=b*(U-U0)+s.sqrt(M*M+c*c*p*p)
assert s.simplify(s.diff(s.diff(H,U),p)-s.diff(s.diff(H,p),U))==0
mp.mp.dps=60
U1,U2,U0n,bn=map(mp.mpf,['10','20','1','.5']); E=lambda u,p:mp.sqrt(u*u+p*p); m=lambda u:(1-bn)*u+bn*U0n
H=lambda u,p:bn*(u-U0n)+mp.sqrt(m(u)**2+p*p)
for P,sign in [(mp.mpf('.01'),-1),(mp.mpf('1000'),1)]:
 ch=bn*((U2-U1)-(E(U2,P)-E(U1,P)))
 assert ch>0
 ca=H(U2,P)-H(U1,P)-E(U2,P)+E(U1,P)
 integral=mp.quad(lambda u:bn+(1-bn)*m(u)/mp.sqrt(m(u)**2+P*P)-u/E(u,P),[U1,U2])
 assert abs(ca-integral)<mp.mpf('1e-50') and mp.sign(ca)==sign
 print('P',mp.nstr(P,5),'same-U hybrid loop',mp.nstr(ch,15),'native-affine-rate hybrid loop',mp.nstr(ca,15),'residual',mp.nstr(abs(ca-integral),8))
print('PASS exact hybrid mixed-partial mismatch, native path closure and finite sign controls')
