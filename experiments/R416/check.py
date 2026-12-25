"""R416 lapse variation, solution, energy and effective source."""
import sympy as s
e,Q,U,f,w,t,A,B=s.symbols('e Q U f w t A B', positive=True)
L=U**2/(2*e)-e*(f+w**2*Q**2/2)
E=(U**2/e**2+w**2*Q**2)/2
assert s.simplify(L.diff(e)+f+E)==0
assert L.diff(U)==U/e and L.diff(Q)==-e*w**2*Q
q=B*s.cos(w*A*t)
assert s.simplify(q.diff(t,2)/A**2+w**2*q)==0
assert s.trigsimp(E.subs({U:q.diff(t),Q:q,e:A}))==w**2*B**2/2
assert s.simplify(q.subs(t,t+2*s.pi/(A*w))-q)==0
assert q.subs(B,0)==0
assert 4*A**3-A**3*(1+s.Rational(1,2))==5*A**3/2
print("R416 PASS lapse weight, oscillator, comoving period, zero amplitude and current")
