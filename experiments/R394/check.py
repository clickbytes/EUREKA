"""R394 sum incidence controls and positive level cancellation."""
from sympy import Matrix, symbols, simplify, sqrt

triangle = Matrix([[1,1,0],[0,1,1],[1,0,1]])
assert triangle.det() == 2
assert triangle.inv()[0,:]*2 == Matrix([[1,-1,1]])
assert triangle[:2,:]*Matrix([1,-1,1]) == Matrix.zeros(2,1)
square = Matrix([[1,1,0,0],[0,1,1,0],[0,0,1,1],[1,0,0,1]])
assert square.rank() == 3
assert square*Matrix([1,-1,1,-1]) == Matrix.zeros(4,1)
r = Matrix(symbols("r0:3"))
assert 2*triangle.inv()*(-triangle*r/2) == -r
x, y, a, b = symbols("x y a b", positive=True)
long = (a*x+b*y)/(a+b)
P, Q = x*long, y*long
assert simplify((a*P+b*Q)/(a+b)-long**2) == 0
assert simplify(sqrt((a*P+b*Q)/(a+b))-long) == 0
assert simplify(2*x*(x+y)/2-x*y-x**2) == 0
print("PASS R394 bipartite alias, odd cycle, rest calibration, positive gap constraint")
