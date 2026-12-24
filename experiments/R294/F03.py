"""R294/F03: field-strength couplings leave the zero- and first-order terms unchanged (exact)."""
import sympy as sp

w, th = sp.symbols("omega theta", real=True)
eta = sp.diag(1, -1, -1, -1)
dot = lambda a, b: (a.T*eta*b)[0]
k = sp.Matrix([w, 0, 0, w])
kp = sp.Matrix([w, w*sp.sin(th), 0, w*sp.cos(th)])
u = sp.Matrix([1, 0, 0, 0])
for e in (sp.Matrix([0, 1, 0, 0]), sp.Matrix([0, 0, 1, 0])):
    for ep in (sp.Matrix([0, sp.cos(th), 0, -sp.sin(th)]), sp.Matrix([0, 0, 1, 0])):
        F = lambda q, a: q*a.T - a*q.T
        F1, F2 = F(k, e), F(kp, ep)
        FF = sum(eta[i, i]*eta[j, j]*F1[i, j]*F2[i, j] for i in range(4) for j in range(4))
        uFF = dot(sp.Matrix([dot(sp.Matrix(F1[:, j]), u) for j in range(4)]),
                  sp.Matrix([dot(sp.Matrix(F2[:, j]), u) for j in range(4)]))
        for x in (sp.expand(FF), sp.expand(uFF)):
            assert x.subs(w, 0) == 0 and sp.diff(x, w).subs(w, 0) == 0
            assert sp.expand(x - w**2*x.subs(w, 1)) == 0  # pure omega^2
# negative control: the term is not zero at second order (angle theta = pi/2, out-of-plane)
e = sp.Matrix([0, 0, 1, 0])
F1, F2 = k*e.T - e*k.T, kp*e.T - e*kp.T
FF = sum(eta[i, i]*eta[j, j]*F1[i, j]*F2[i, j] for i in range(4) for j in range(4))
assert sp.expand(FF.subs(th, sp.pi/2)) != 0
print("PASS F03")
