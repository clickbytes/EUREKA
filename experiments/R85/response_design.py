"""Exact design controls for the proposed R85 T05 response."""
import sympy as s
from itertools import combinations

u, z, beta, coupling, offset = s.symbols('u z beta coupling offset', real=True)
params = s.Matrix([beta, coupling, offset])
settings = {'zero': (0, 0), 'lapse': (1, 0), 'prepare': (0, 1), 'reverse': (0, -1)}

def matrix(names):
    return s.Matrix([(*settings[name], 1) for name in names])

# A linear parameter is identifiable exactly when every null direction
# has zero component along that parameter.
for size in range(1, len(settings)+1):
    for names in combinations(settings, size):
        design = matrix(names)
        null = design.nullspace()
        identifiable = all(vector[1] == 0 for vector in null)
        if identifiable:
            print('lambda identifiable', names, 'rank', design.rank())
        else:
            assert any(vector[1] != 0 and design*vector == s.zeros(size,1) for vector in null)
assert matrix(('zero','prepare')).rank() == 2
assert matrix(('prepare','reverse')).nullspace() == [s.Matrix([1,0,0])]
assert matrix(('zero','lapse','prepare')).det() == 1
assert all(matrix(names).rank() < 3 for names in combinations(settings,2))

# Degenerate calibrated source and lapse contrasts.
collinear = s.Matrix([[0,0,1],[1,2,1],[-1,-2,1]])
assert collinear*s.Matrix([-2,1,0]) == s.zeros(3,1)
zero_source = s.Matrix([[0,0,1],[1,0,1],[-1,0,1]])
assert zero_source*s.Matrix([0,1,0]) == s.zeros(3,1)
# An offset drift proportional to z exactly absorbs a changed coupling.
shift = s.symbols('d')
assert s.expand(beta*u+(coupling+shift)*z+(offset-shift*z)-(beta*u+coupling*z+offset)) == 0

# Noise amplification after zero-setting subtraction and slope inversion.
a, d = s.symbols('a d', nonzero=True, real=True)
design = s.Matrix([[0,0,1],[a,0,1],[a,d,1]])
assert design.det() == a*d
assert design.inv()[1,:] == s.Matrix([[0,-1/d,1/d]])
error = s.Rational(1,10**8)
for contrast in [s.Rational(1,2),s.Rational(1,100),s.Rational(1,10**6)]:
    worst = 2*error/contrast
    actual = (design.subs({a:1,d:contrast}).inv()*s.Matrix([0,-error,error]))[1]
    assert actual == worst
    print('contrast',contrast,'sharp |delta lambda|',worst)
print('PASS proposed response rank, nuisance ambiguity, sharp deterministic noise bound')
