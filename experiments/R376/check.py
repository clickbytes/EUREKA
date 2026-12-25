"""Exact rank and positive witnesses. Entries use a marked orthonormal tetrad."""
import sympy as sp

axes = [sp.eye(3)[:, i] for i in range(3)]
zero = sp.zeros(3, 1)
pairs = [(0, 1), (0, 2), (1, 2)]
tilts = [(axes[i]+axes[j])/sp.sqrt(2) for i, j in pairs]
directions = [sign*axis for axis in axes for sign in (1, -1)] + tilts
h = sp.symbols("h", positive=True)
velocities = [zero] + [h*axis for axis in directions[:5]+tilts]


def ray(direction):
    k = sp.Matrix([1, *direction])
    assert (direction.T*direction)[0] == 1
    return k*k.T


def readings(tensor):
    result = []
    for velocity in velocities:
        covector = sp.Matrix([-1, *velocity])
        result.append((covector.T*tensor*covector)[0].expand())
    return sp.Matrix(result)


def entries(tensor):
    return sp.Matrix([tensor[0, 0], *tensor[1:, 0], tensor[1, 1], tensor[2, 2],
                      tensor[1, 2], tensor[1, 3], tensor[2, 3]])


basis = [ray(direction) for direction in directions]
assert sp.Matrix.hstack(*map(entries, basis)).rank() == 9
params = sp.symbols("e j1 j2 j3 p11 p22 p12 p13 p23")
e, j1, j2, j3, p11, p22, p12, p13, p23 = params
T = sp.Matrix([[e, j1, j2, j3], [j1, p11, p12, p13],
               [j2, p12, p22, p23], [j3, p13, p23, e-p11-p22]])
design = readings(T).jacobian(params)
assert sp.factor(design.det()) != 0
assert design.subs(h, 0).rank() == 1
assert design.subs(h, sp.Rational(3, 5)).rank() == 9
assert design[:-1, :].subs(h, sp.Rational(3, 5)).rank() == 8
blind = sp.zeros(4)
blind[3, 3] = 1
blind[3, 0] = blind[0, 3] = h/2
for i in (1, 2):
    blind[3, i] = blind[i, 3] = 1/sp.sqrt(2) - sp.Rational(1, 2)
assert readings(blind).applyfunc(sp.simplify) == sp.zeros(9, 1)
fields = []
for sign in (1, -1):
    diagonal = (axes[1] + sign*axes[2])/sp.sqrt(2)
    fields.append(ray(diagonal) + ray(-diagonal))
assert readings(fields[0]-fields[1]) == sp.Matrix([0]*8+[2*h**2])
assert readings(fields[0]+ray(axes[1]))[:8, :] == readings(fields[1]+ray(axes[1]))[:8, :]
reflection = sp.diag(1, 1, 1, -1)
assert reflection*(fields[0]+ray(axes[1]))*reflection == fields[1]+ray(axes[1])
print("R376 exact design determinant", sp.factor(design.det()))
print("R376 physical span, zero speed, dropped stress and two rest directions PASS")
