import sympy as s

D,c,U,Q,p = s.symbols('D c U Q p',positive=True)
eps, v = s.symbols('eps v',real=True)
out, back = [D*(1+sign*eps)/c for sign in (1,-1)]
assert s.simplify(out+back-2*D/c) == 0
assert out.subs(eps,0) == back.subs(eps,0)
assert out.subs(eps,s.S.Half) == 3*back.subs(eps,s.S.Half)
E = s.sqrt(U**2+(p*c)**2)
assert E.diff(U) == U/E and E.diff(p) == p*c**2/E
future = E.subs(U,U+Q)
assert s.expand((future-E)*(future+E)-Q*(2*U+Q)) == 0
gamma = 1/s.sqrt(1-(v/c)**2)
assert s.simplify((gamma*Q)**2-(gamma*v*Q/c)**2-Q**2) == 0
assert s.simplify((gamma-1).diff(v)-v*gamma**3/c**2) == 0
for radiation, bound, kinetic in [(0,0,10),(2,0,8),(2,-1,9)]:
    assert kinetic+radiation+bound == 10
print("PASS clock split, energy partition and receiver transfer")
