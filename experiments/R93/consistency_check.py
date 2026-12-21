import sympy as s
import mpmath as mp
beta=s.symbols('beta',real=True)
zR=beta/s.sqrt(1-beta**2); gR=s.sqrt(1-beta**2)
zL=s.atanh(beta); gL=1-s.log(1-beta**2)/2-beta*s.atanh(beta)
assert s.simplify(s.diff(gR,beta)+zR)==0
assert s.simplify(s.diff(gL,beta)+zL)==0
mp.mp.dps=60
zr=lambda b:b/mp.sqrt(1-b*b); gr=lambda b:mp.sqrt(1-b*b)
zl=mp.atanh; gl=lambda b:1-mp.log(1-b*b)/2-b*mp.atanh(b)
for a,b in [(mp.mpf('.1'),mp.mpf('.2')),(mp.mpf('.6'),mp.mpf('.62'))]:
 for z,g in [(zr,gr),(zl,gl)]:
  mean=-(g(b)-g(a))/(b-a)
  assert z(a)<mean<z(b)
  assert abs(mean-mp.quad(z,[a,b])/(b-a))<mp.mpf('1e-55')
 D=-(gl(b)-gl(a))/(b-a)
 err=2*mp.mpf('1e-5')/(b-a)+mp.mpf('.001')
 overlap=zr(a)-err<=D<=zr(b)+err
 print('interval',mp.nstr(a),mp.nstr(b),'hybrid mean',mp.nstr(D,18),'root low',mp.nstr(zr(a),18),'combined tolerance',mp.nstr(err,8),'overlap',overlap)
 assert overlap==(a<mp.mpf('.5'))
print('PASS calibrated finite secant test; coarse hybrid hides mismatch, narrower high-speed interval rejects')
