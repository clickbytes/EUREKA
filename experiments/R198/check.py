"""R198. Exact finite interval controls for free row and window factors."""

from itertools import permutations

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


def require(condition):
    if not condition:
        raise AssertionError("failed exact comparison")


# F01. A positive product array is exactly recovered from one row and column.
r, s, t, u = sp.symbols("r s t u", positive=True)
product = sp.Matrix([r, s])*sp.Matrix([[t, u]])
equal(product.det(), 0)
equal(product[1, 0]*product[0, 1]/product[0, 0], product[1, 1])


# F02. Work in units of ln(2) for the two-by-two example.
# The displayed fitted logs realize the signed rectangle residuals.
quarter = sp.Rational(1, 4)
small = sp.Matrix([[0, 0], [0, 1]])
fit = sp.Matrix([[-1, 1], [1, 3]])/4
equal(fit[0, 0]+fit[1, 1]-fit[0, 1]-fit[1, 0], 0)
equal(max(abs(v) for v in small-fit), quarter)
equal(quarter*sp.log(2), sp.log(2)/4)
fixed_rows = sp.Matrix([[0, 1], [0, 1]])/2
equal(max(abs(v) for v in small-fixed_rows), sp.S.Half)
equal((small[1, 1]-small[0, 1])/2, sp.S.Half)


# F03. Enumerate only the small exact control arrays, not measured data.
def cycle_bound(logs, k):
    sums = [abs(sum(logs[i[j], c[j]]-logs[i[(j+1) % k], c[j]]
                    for j in range(k))) for i in permutations(range(logs.rows), k)
            for c in permutations(range(logs.cols), k)]
    return max(sums, default=sp.S.Zero)/(2*k)


def threshold(logs):
    return max([sp.S.Zero]+[cycle_bound(logs, k)
                            for k in range(2, min(logs.shape)+1)])


def potentials(logs, tolerance):
    # All initial distances are zero via a common auxiliary source.
    n = logs.rows+logs.cols
    distances = [sp.S.Zero]*n
    edges = []
    for i in range(logs.rows):
        for j in range(logs.cols):
            col = logs.rows+j
            edges.extend([(col, i, tolerance+logs[i, j]),
                          (i, col, tolerance-logs[i, j])])
    for _ in range(n-1):
        for i, j, length in edges:
            distances[j] = min(distances[j], distances[i]+length)
    if any(distances[j] > distances[i]+length for i, j, length in edges):
        return None
    return sp.Matrix(logs.rows, logs.cols,
                     lambda i, j: distances[i]-distances[logs.rows+j])


equal(threshold(small), quarter)
for logs in (sp.Matrix([[3, -1, 5]]), sp.Matrix([3, -1, 5]),
             sp.Matrix([[5, -1, 2], [6, 0, 3]])):
    equal(threshold(logs), 0)
    require(potentials(logs, 0) == logs)
require(potentials(small, 0) is None)
equal(max(abs(v) for v in small-potentials(small, quarter)), quarter)

# F04. Log constraints versus rank of the positive count array.
large = sp.Matrix([[1, -1, 0], [0, 1, -1], [-1, 0, 1]])
equal(cycle_bound(large, 2), sp.Rational(3, 4))
equal(cycle_bound(large, 3), 1)
equal(threshold(large), 1)
require(potentials(large, sp.Rational(3, 4)) is None)
require(potentials(large, 1) == sp.zeros(3))
# Row and column shifts leave the threshold unchanged.
shifted = large+sp.Matrix([[i-j for j in range(3)] for i in range(3)])
equal(threshold(shifted), 1)
equal(max(abs(v) for v in shifted-potentials(shifted, 1)), 1)
z = sp.symbols("z", positive=True)  # z=exp(1)>1
counts = large.applyfunc(lambda value: z**value)
equal(counts.det(), (z**3-1)**2/z**3)
# Distinct composition rows can overlap the fixed-ratio hypothesis for
# equal integrated scale ratios, or separate from it for unequal ratios.
equal(sp.Matrix([[1, 2], [3, 6]]).rank(), 1)
equal(sp.Matrix([[1, 1], [1, 2]]).rank(), 2)

# F05. A nonconstant positive common modulation preserves relative rates.
v = sp.symbols("v", real=True)
modulation = 1+sp.sin(2*sp.pi*v)/2
equal(sp.integrate(modulation, (v, 0, 1)), 1)
equal((r*modulation)/(s*modulation), r/s)
# Constant unit rates but unmatched durations or independent cell gains.
bad = sp.Matrix([[1, 1], [1, 2]])
equal(sp.ones(2).multiply_elementwise(bad).det(), 1)
print("R198 F01–F05: products, free and fixed rows, cycle thresholds and rank controls PASS")
