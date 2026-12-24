import sympy as sp

mx, my, mz, qx, qy, qz, lx, ly, G, f = sp.symbols('mx my mz qx qy qz lx ly G f')
# unknown source functions of three bodies: third law m_i h_j = m_j h_i leaves one constant
m = sp.symbols('n1:4', positive=True)
h = sp.symbols('h1:4')
sol = sp.solve([m[i]*h[j] - m[j]*h[i] for i in range(3) for j in range(i+1, 3)], h[1:], dict=True)
assert len(sol) == 1 and all(sp.simplify(sol[0][h[j]]/m[j] - h[0]/m[0]) == 0 for j in (1, 2))
assert sp.Matrix([[m[1], -m[0], 0], [m[2], 0, -m[0]], [0, m[2], -m[1]]]).rank() == 2

# without M3
F_xy, F_yx = mx*ly*my*f, my*lx*mx*f
assert sp.factor(F_xy - F_yx) == sp.factor(mx*my*f*(ly - lx))
assert (F_xy - F_yx) != 0
# superposition holds: source terms add
assert sp.expand(mx*(ly*my+lx*mz)*f - mx*ly*my*f - mx*lx*mz*f) == 0

# without M2
def F(a, b):
    return a[0]*b[0] + a[1]*b[1]
X, Y, Z = (mx, qx), (my, qy), (mz, qz)
assert sp.expand(F(X, Y) - F(Y, X)) == 0
assert sp.expand(F(X, (my+mz, qy+qz)) - F(X, Y) - F(X, Z)) == 0
mat = sp.Matrix([[F(a, b) for b in [(1, 0), (1, 1)]] for a in [(1, 0), (1, 1)]])
assert mat.det() == 1
assert F((1, 0), (1, 1))/1 != F((1, 1), (1, 1))/1

# composite source
assert sp.expand(G*f*(my+mz) - G*f*my - G*f*mz) == 0
# negative control: square-root source is not additive
assert sp.sqrt(1+1) != sp.sqrt(1)+sp.sqrt(1)
print('F02 ok')
