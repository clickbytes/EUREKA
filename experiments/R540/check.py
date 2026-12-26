"""Finite exact controls for the four- and five-gate tests."""
import sympy as s

d = s.symbols("d", real=True)
a = 1+2*d
M = s.Matrix([[-1,a,-a,1,0],[0,-1,a,-a,1]])
co = [1,d]
si = [0,1]
for v in [co,si]:
    for j in range(3):
        v.append(s.expand(2*d*v[-1]-v[-2]))
assert (M*s.Matrix.hstack(s.ones(5,1), s.Matrix(co),s.Matrix(si))).applyfunc(s.expand) == s.zeros(2,3)
assert M[:,[0,4]].det() == -1
print("PASS AK1 differences and full row rank")

def gauges(matrix, y):
    residual = matrix*y
    def det(v, w):
        return v[0]*w[1]-v[1]*w[0]
    cols = list(matrix.columnspace())  # rank witness only
    assert len(cols)==2
    generators = [matrix[:,j] for j in range(matrix.cols)]
    return [abs(det(v,residual))/sum(abs(det(v,w)) for w in generators)
            for v in generators if v!=s.zeros(2,1)]

test = M.subs(d,-s.Rational(1,2))
r = abs((test*s.Matrix([0,0,0,4,0]))[0])
assert sum(abs(z) for z in test[0,:]) == 2 < r <= 4+4*s.Rational(1,2)
print("PASS AK2 strict gap at d=-1/2")
m0 = M.subs(d,0)
y = s.Matrix([0,2,4,6,8])
assert m0*y == s.Matrix([4,4])
assert max(gauges(m0,y)) == 4
assert m0*s.ones(5,1)*4 == s.zeros(2,1)
assert max(gauges(test, s.Matrix([0,0,0,2,2]))) == 1
print("PASS AK3 shared error radius 4 versus rowwise 1, plus equality")
alternating = s.Matrix([1,-1,1,-1,1])
assert M.subs(d,-1)*alternating == s.zeros(2,1)
indices = s.Matrix(range(5))
assert M.subs(d,1)*indices == s.zeros(2,1)
assert M.subs(d,-1)*s.Matrix([(-1)**j*j for j in range(5)]) == s.zeros(2,1)
print("PASS AK4-AK5 repeated-root false positives at both endpoints")
