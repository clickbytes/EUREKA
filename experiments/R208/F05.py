"""E-032. Common secants, matched-speed phase, chord bounds and aliases."""
import sympy as s

p,U = s.symbols('p U',real=True)
c,P,M,h,z,t,L,K = s.symbols('c P M h z t L K',positive=True)
R,C = s.Function('R')(p),s.Function('C')(p)
affine = R*U+C
assert s.expand(affine.subs(U,U+h)-affine-h*R) == 0
assert affine.diff(p,U) == R.diff(p)
bounded = U*(1+c*P*s.log(s.cosh(p/P))/M)
assert bounded.subs(p,0) == U
assert s.simplify(bounded.diff(p)-c*U*s.tanh(p/P)/M) == 0
f = s.Function('f')(z)
g = f-z*f.diff(z)
H = U*f.subs(z,c*p/U)
assert s.simplify(H-p*H.diff(p)-U*H.diff(U)) == 0
assert s.simplify(H.diff(U)-g.subs(z,c*p/U)) == 0
assert g.diff(z) == -z*f.diff(z,2)
beta = s.symbols('beta',real=True)
root = s.sqrt(1-beta**2)
lograte = 1-s.log(1-beta**2)/2-beta*s.atanh(beta)
assert s.series(lograte-root,beta,0,6).removeO() == beta**4/24
assert s.simplify(lograte.diff(beta)+s.atanh(beta)) == 0
assert s.simplify(root.diff(beta)+beta/root) == 0
# Root example cp=3, U=4 gives H_U=4/5. Hold beta=3/5 or cp=3 at U=8.
assert (s.sqrt(73)-5)/4 > s.Rational(4,5)
assert s.sqrt(8**2+6**2)-6*s.Rational(3,5) == 8*s.Rational(4,5)
left,right = s.symbols('left right',real=True)
assert s.expand(left*t-(left*t+right*(L-t))*t/L-t*(L-t)*(left-right)/L) == 0
assert s.expand(L**2/4-t*(L-t)-(L/2-t)**2) == 0
assert (K*(L*t-t**2)/2).subs(t,L/2) == K*L**2/8
# Integer-frequency sine, calibrated grid spacing h and hidden curvature.
n,j = s.symbols('n j',integer=True,positive=True)
wave = 2*s.pi*n*U/h
alias = U+h*s.tanh(p/P)*s.sin(wave)/(4*s.pi*n)
assert alias.subs(p,0) == U and alias.subs(U,h*j) == h*j
assert s.simplify(alias.diff(U)-1-s.tanh(p/P)*s.cos(wave)/2) == 0
assert s.simplify(alias.diff(p)-h*s.sin(wave)/(4*s.pi*n*P*s.cosh(p/P)**2)) == 0
assert s.simplify(alias.diff(U,2).subs(U,h/(4*n))+s.pi*n*s.tanh(p/P)/h) == 0
print('PASS F05 affine gaps, bounded domain, local equality, phase secants, chord errors and hidden curvature')
