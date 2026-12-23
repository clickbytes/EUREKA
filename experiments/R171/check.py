"""R171. Exact checks for three positive transitions at matched events."""

import sympy as sp


def equal(left, right):
    delta = left - right
    terms = delta if isinstance(delta, sp.MatrixBase) else [delta]
    for term in terms:
        error = sp.cancel(term)
        if error != 0:
            raise AssertionError(error)


x, y, L, h, t = sp.symbols("x y L h t", positive=True)
A, B, C, G = [sp.Function(name, positive=True)(x, y) for name in "ABCG"]


def K(gap):
    return sp.Matrix([[z * gap.diff(z) / gap for z in (x, y)]])


def response(first, second, ref):
    return K(first / ref).col_join(K(second / ref)).applyfunc(sp.cancel)


# F01. A, B relative to C, then C, B relative to A.
r, s = A / C, B / C
equal((L*A/h)/(L*C/h), r)
equal((L*B/h)/(L*C/h), s)
equal((A/B)*s/r, 1)
equal(C/A, 1/r)
equal(B/A, s/r)

# F02. The common multiplier may itself depend on x and y.
J = response(A, B, C)
equal(J, (K(A)-K(C)).col_join(K(B)-K(C)))
equal(response(G*A, G*B, G*C), J)
T = sp.Matrix([[-1, 0], [-1, 1]])
equal(response(C, B, A), T*J)
equal(T*T, sp.eye(2))
equal(T.det(), -1)

# F03. Check both products of the adjugate before dividing by the determinant.
a, b, c, d, p, q, e = sp.symbols("a b c d p q e", real=True)
M = sp.Matrix([[a, b], [c, d]])
D = a*d-b*c
adj = sp.Matrix([[d, -b], [-c, a]])
equal(M*adj, D*sp.eye(2))
equal(adj*M, D*sp.eye(2))
equal((T*M).det(), -D)
obs = sp.Matrix([p, q])
solution = sp.Matrix([d*p-b*q, a*q-c*p])/D  # D != 0
equal(M*solution, obs)
equal(response(x, y, sp.S.One), sp.eye(2))
near = sp.Matrix([[1, 1], [1, 1+e]])
equal(near.det(), e)
equal(near.inv()*obs, sp.Matrix([p-(q-p)/e, (q-p)/e]))  # e != 0
equal(near.subs(e, 0).rank(), 1)

# F04. Invisible parameter change, compatibility and null input.
aligned = response(x*y, (x*y)**2, sp.S.One)
equal(aligned, sp.Matrix([[1, 1], [2, 2]]))
equal(aligned*sp.Matrix([1, -1]), sp.zeros(2, 1))
equal(aligned.row_join(sp.Matrix([1, 0])).rank(), 2)
equal(aligned.row_join(sp.Matrix([p, 2*p])).rank(), 1)
for ratio in (x*y, (x*y)**2):
    equal(ratio.subs({x: t*x, y: y/t}), ratio)
flat = response(x, x, x)
equal(flat.rank(), 0)
equal(flat.row_join(sp.Matrix([0, 1])).rank(), 1)
equal(M*sp.zeros(2, 1), sp.zeros(2, 1))
linear = [k*(m+n*x) for k, m, n in
          (sp.symbols(f"k{i} m{i} n{i}", positive=True) for i in range(3))]
equal(response(*linear)[:, 1], sp.zeros(2, 1))

# F05. Distinct states agree at finite separation despite regular local maps.
ratios = sp.Matrix([x, y+1/y])
fold = response(*ratios, sp.S.One)
equal(fold.det(), (y**2-1)/(y**2+1))
half = sp.Rational(1, 2)
equal(ratios.subs(y, 2), ratios.subs(y, half))
equal(fold.det().subs(y, 2), sp.Rational(3, 5))
equal(fold.det().subs(y, half), -sp.Rational(3, 5))
equal(fold.det().subs(y, 1), 0)

print("R171 F01–F05: ratios, rank, inverse, singular controls and finite ambiguity PASS")
